# // stdlib
from concurrent.futures import Future
from urllib.parse import quote_plus
from dataclasses import dataclass
import threading
import logging
import random
import math
import time
import sys

# // packages
from PySide6.QtGui import QAction, QCursor, QDesktopServices, QIcon, QScreen
from PySide6.QtWidgets import QApplication, QMenu, QSystemTrayIcon
from PySide6.QtCore import QPoint, QPointF, QRect, Qt, QTimer, QUrl
from PySide6.QtNetwork import QLocalServer

# // modules
from .windows import UNMANAGED, ClickWindow, OverlayWindow
from .updates import RELEASE_PAGE_URL, UpdateCheck
from .director import Checkup, Director
from .roblox import scheduler, tween_service
from .settings.window import SettingsWindow
from .draw.overlay import OverlayPainter
from .config import FOLLOW_ME, Config
from .files import ASSETS, read_json
from .lines import her_pc, visit
from .watch import Seen, Window
from .death import DeathScreen
from .dialogue import Dialogue
from .gui import Gui, Layout
from .assets import Assets
from .client import Client
from .audio import Mixer
from . import VERSION, config
from . import watch_questions
from . import shutdown
from . import force
from . import watch
from . import data

# // constants
FIRST_VISIT_DELAY = 20
AFK_TIMEOUT = 60
AWAY_TIME = 45 * 60
GLANCE_INTERVAL = 3
SHARE_CHECK_INTERVAL = 5
PULL_BACK_INTERVAL = 0.5
FPS = 60
FRAME_INTERVAL = int(1000 / FPS)
RAISE_INTERVAL = 0.5

# // types


@dataclass
class PendingVisit:
    theme: str
    give_up_at: float

    look: Future[Seen | None] | None = None
    look_give_up_at: float = 0.0
    checkup: Checkup | None = None
    closing: bool = False
    command: dict | None = None


# // state

log = logging.getLogger(__name__)

# // functions


def _shown_mood(command: dict) -> str:
    return command["Encounter"].get("MoodBefore", command["Mood"])


def _look(result: Future[Seen | None]) -> None:
    try:
        seen = watch.look()
    except Exception:
        log.warning("watch: couldnt look at the pc")
        seen = None

    result.set_result(seen)


def _overlay_geometry(screen: QScreen) -> QRect:
    return screen.availableGeometry() if sys.platform == "darwin" else screen.geometry()


def _check_sharing(result: Future[bool]) -> None:
    try:
        sharing = watch.sharing()
    except Exception:
        log.warning("watch: couldnt check for a screen share")
        sharing = False

    result.set_result(sharing)


# // api


class App:
    def __init__(self, qapp: QApplication, config: Config, muted: bool, server: QLocalServer):
        self.qapp = qapp
        self.config = config
        self.muted = muted
        self.server = server
        self.screen_geometry = _overlay_geometry(self._chosen_screen())

        self.assets = Assets(ASSETS)
        self.gui = Gui()
        self.layout = Layout(self.screen_geometry.width(), self.screen_geometry.height())
        self.overlay_painter = OverlayPainter(self.gui, self.layout, self.assets)
        self.dialogue = Dialogue(self.gui, self.layout, self.assets)
        self.mixer = Mixer(ASSETS / "sounds", 0.0 if muted else config.volume / 100)
        self.crumble_sound = self.mixer.sound(data.CRUMBLE_SOUND, data.SFX_VOLUME)
        for path in data.all_image_paths():
            self.assets.image(path)

        self.director = Director(config)
        self.director.start_run()
        qapp.aboutToQuit.connect(self.director.end_run)
        self.client = Client(self.gui, self.dialogue, self.mixer, self._send_to_director, config, watch.idle_time)
        self.director.client = self.client
        self.director.died.connect(self._on_died)
        self.director.closing.connect(self._close_app)
        self.client.hidden.connect(self._on_hidden)
        self.client.snapped.connect(force.pause_media)
        self.client.use_pc = self._use_pc

        self.overlay = OverlayWindow(self.overlay_painter, self.screen_geometry)
        self.click_window = ClickWindow(self.screen_geometry, self._on_press, self._on_release)
        self.settings_window = SettingsWindow(self.assets, self.mixer, config, self._on_setting_changed)
        qapp.screenAdded.connect(lambda _screen: self.settings_window.update_screens())
        qapp.screenRemoved.connect(lambda _screen: self.settings_window.update_screens())
        self.windows_shown = False
        self.raised_at = 0.0

        self.death_screen = DeathScreen(self.assets)
        self.death_screen.covered.connect(self._on_covered)
        self.death_screen.revived.connect(self._on_revived)
        self.death_screen.exited.connect(self.quit)
        self.death_screen.lines_done.connect(self._shut_down)
        self.dead = False

        self.visiting = False
        self.event_window: Window | None = None
        self.share_event = False
        self.called = False
        self.away = False
        self.back = False
        self.locked_at: float | None = None
        self.unlocked_at = -math.inf
        self.pending: PendingVisit | None = None
        self.started_at = time.perf_counter()
        self.last_tick_at = 0.0
        self.last_wall_at = time.time()
        self.next_glance_at = 0.0
        self.next_order_check_at = 0.0
        self.next_visit_at = float(FIRST_VISIT_DELAY)
        self.visit_ended_at = 0.0
        self.hovered_buttons = set()
        self.pressed_button = None

        self.front_topic: str | None = None
        self.fullscreen_check_failed = False

        self.sharing: bool | None = None
        self.share_started = False
        self.pending_share_check: Future[bool] | None = None
        self.next_share_check_at = 0.0

        self.leaving = False
        self.saying_goodbye = False

        self.next_pull_back_at = 0.0
        self.next_notification_at: float | None = None
        self.after_quit_timer = QTimer()
        self.after_quit_timer.timeout.connect(self._check_after_quit)
        self.after_quit_at = 0.0
        self.after_quit_sent = False

        self._build_tray()
        server.newConnection.connect(self._on_second_launch)
        self.update_check = UpdateCheck()
        self.update_check.found.connect(self._on_update_found)
        self.update_check.start()

        self.timer = QTimer()
        self.timer.setTimerType(Qt.TimerType.PreciseTimer)
        self.timer.timeout.connect(self._tick)
        self.timer.start(FRAME_INTERVAL)
        watch.turn_on_extensions()
        if config.can_watch:
            self._ask_access(False)

    def _chosen_screen(self):
        screens = self.qapp.screens()
        if self.config.screen != FOLLOW_ME:
            number = int(self.config.screen)

            return screens[number - 1] if number <= len(screens) else self.qapp.primaryScreen()

        rect = watch.front_rect()
        if rect is not None:
            left, top, right, bottom = rect
            center = QPoint((left + right) // 2, (top + bottom) // 2)
            for screen in screens:
                geometry = screen.geometry()
                if sys.platform != "darwin":
                    geometry = QRect(geometry.topLeft(), geometry.size() * screen.devicePixelRatio())

                if geometry.contains(center):
                    return screen

        return self.qapp.screenAt(QCursor.pos()) or self.qapp.primaryScreen()

    def _move_to_chosen_screen(self):
        screen = self._chosen_screen()
        self.screen_geometry = _overlay_geometry(screen)
        self.layout.width = float(self.screen_geometry.width())
        self.layout.height = float(self.screen_geometry.height())
        self.overlay.setScreen(screen)
        self.click_window.setScreen(screen)
        self.overlay.setGeometry(self.screen_geometry)
        self.click_window.setGeometry(self.screen_geometry)

    def _build_tray(self):
        self.menu = QMenu()
        self.settings_action = self.menu.addAction("Settings")
        self.settings_action.triggered.connect(self.open_settings)
        self.call_action = self.menu.addAction("Call Her")
        self.call_action.triggered.connect(self.call_her)
        self.menu.addAction("Quit").triggered.connect(self.say_goodbye)
        self.menu.aboutToShow.connect(self._refresh_tray_menu)

        self.tray_icons = {mood: QIcon(str(ASSETS / "images" / "tray" / f"{mood.lower()}.png")) for mood in data.THEMES}
        self.tray_mood = self.director.mood
        self.tray_tooltip = "Una"
        self.tray = QSystemTrayIcon(self.tray_icons[self.tray_mood], self.qapp)
        self.tray.setContextMenu(self.menu)
        self.tray.setToolTip(self.tray_tooltip)
        self.tray.activated.connect(self._on_tray_activated)
        self.tray.show()

    def _can_call(self):
        return not self.visiting and not self.dead and self.pending is None and not self.settings_window.isVisible()

    def _refresh_tray_menu(self):
        self.settings_action.setEnabled(not self.dead)
        self.call_action.setEnabled(self._can_call())

    def _on_tray_activated(self, reason):
        if reason == QSystemTrayIcon.ActivationReason.DoubleClick:
            self.open_settings()

    def _on_update_found(self, version):
        update = QAction(f"Update To {version}", self.menu)
        update.triggered.connect(lambda: QDesktopServices.openUrl(QUrl(RELEASE_PAGE_URL)))
        self.menu.insertAction(self.menu.actions()[0], update)

    def _on_second_launch(self):
        connection = self.server.nextPendingConnection()
        if connection is not None:
            connection.deleteLater()

        self.open_settings()

    def _ask_access(self, chosen: bool) -> None:
        missing = watch.missing_access()
        if missing is not None:
            asked = f"{VERSION}:{missing}"
            prompts_again = missing != "desktop folder"
            if not chosen and prompts_again and self.config.asked_access == asked:
                return

            self.config.asked_access = asked
            config.save(self.config)

        watch.ask_access()

    def _on_setting_changed(self, field):
        if field in ("character", "beyond_the_game"):
            self.director.change_max_hearts()

        if field == "volume":
            self.mixer.master = 0.0 if self.muted else self.config.volume / 100
        elif field == "screen":
            self._move_to_chosen_screen()
        elif field == "visit_minutes" and not self.visiting:
            self._schedule_next_visit()
        elif field in ("beyond_the_game", "watch_me") and not self.config.can_watch:
            self.director.clear_usage()
            self.director.clear_orders()
            self.front_topic = None
        elif field in ("beyond_the_game", "watch_me"):
            self._ask_access(True)

        if not self.config.can_use_pc:
            self.director.stop_bedtime()

    def _send_to_director(self, message):
        def deliver():
            if not self.dead:
                self.director.on_client(message)

        scheduler.defer(deliver)

    def _now(self):
        return time.perf_counter() - self.started_at

    def _schedule_next_visit(self):
        now = self._now()
        self.next_visit_at = now + self.director.next_visit_delay()

    def _fullscreen(self):
        fullscreen = watch.fullscreen()
        if fullscreen is None:
            if not self.fullscreen_check_failed:
                log.warning("fullscreen: couldnt check for a fullscreen app")

            self.fullscreen_check_failed = True

            return False

        return fullscreen

    def _blocked(self) -> bool:
        return (
            watch.idle_time() > AFK_TIMEOUT or watch.locked() or self.settings_window.isVisible() or self._fullscreen()
        )

    def _queue(self, pending: PendingVisit) -> None:
        self.mixer.refresh()
        self.mixer.prepare(pending.theme)
        self.pending = pending

    def _begin_visit(self, event_window: Window | None = None, share: bool = False):
        self._move_to_chosen_screen()
        self.event_window = event_window
        self.share_event = share
        self.visiting = True
        self.director.decay_stats()
        now = self._now()
        look = None
        if self.config.can_watch:
            look = Future()
            threading.Thread(target=_look, args=(look,), daemon=True).start()

        theme = data.THEMES[self.director.mood]
        self._queue(PendingVisit(theme=theme, give_up_at=now + 5.0, look=look, look_give_up_at=now + 3.0))

    def _build_visit(self, look: Future[Seen | None] | None) -> dict:
        if look is not None and not look.done():
            log.warning("watch: looking at the pc timed out")

        seen = look.result() if look is not None and look.done() else None
        command = self.director.build_command(seen, self.event_window, self.called, self.back, self.share_event)
        self.event_window = None
        self.called = False
        self.back = False
        self.share_event = False

        return command

    def _build_checkup(self, checkup: Checkup, closing: bool) -> dict | None:
        busy = watch.idle_time() > AFK_TIMEOUT or watch.locked() or self.settings_window.isVisible()
        if busy or (not closing and self._fullscreen()):
            return None

        if closing and not self._close_app(checkup.entry_id):
            return None

        return self.director.build_checkup(checkup, closed=closing)

    def _start_pending_visit(self, pending: PendingVisit):
        now = self._now()
        looking = pending.look is not None and not pending.look.done() and now < pending.look_give_up_at
        loading = not self.mixer.is_ready(pending.theme) and now < pending.give_up_at
        if looking or loading:
            return

        self.pending = None
        locked = watch.locked()
        if locked and self.saying_goodbye:
            self.quit()

            return

        if locked:
            command = None
        elif pending.command is not None:
            command = pending.command
        elif pending.checkup is not None:
            command = self._build_checkup(pending.checkup, pending.closing)
        elif not self.called and self._blocked():
            command = None
            self.next_visit_at = now + 3.0
        else:
            command = self._build_visit(pending.look)

        if command is None:
            self.visiting = False
            self.event_window = None
            self.share_event = False
            self.called = False

            return

        theme = data.THEMES[_shown_mood(command)]
        if theme != pending.theme:
            self._queue(PendingVisit(theme=theme, give_up_at=now + 5.0, command=command))

            return

        self.client.on_command(command)

    def _queue_command(self, command):
        self._move_to_chosen_screen()
        self.visiting = True
        self._queue(
            PendingVisit(theme=data.THEMES[_shown_mood(command)], give_up_at=self._now() + 5.0, command=command)
        )

    def _start_goodbye(self):
        self.saying_goodbye = True
        self._queue_command(self.director.build_goodbye())

    def _on_hidden(self, parting: bool = False):
        if self.leaving:
            if self.saying_goodbye:
                self.quit()
            else:
                self._start_goodbye()

            return

        action = self.director.pc_action
        self.visiting = False
        self.visit_ended_at = self._now()
        self.director.end_visit()
        if self.director.lost:
            self.director.revive()
            self.play_death_screen(self.config.can_shut_down)

            return

        self._schedule_next_visit()
        if not parting or not self.config.can_use_pc or watch.locked():
            return

        if action == "Clock":
            force.open_clock()
            self.director.start_bedtime()
        elif action == "Lock":
            force.lock_screen()
        elif action == "Search" and watch.idle_time() <= AFK_TIMEOUT:
            query = self.director.search_query(self.director.mood)
            QDesktopServices.openUrl(QUrl(f"https://www.google.com/search?q={quote_plus(query)}"))

    def _use_pc(self, action: str) -> bool:
        target = self.director.pc_target
        if target is None or not self.director.can_do(action) or watch.locked():
            return False

        if action == "OpenDm":
            return force.open_dm(target)

        shown = force.show_file(target)
        if shown:
            self.director.show_file()

        return shown

    def _on_died(self, *_):
        self.director.revive()
        if self.leaving:
            self.quit()

            return

        self.client.die()
        self.play_death_screen(self.config.can_shut_down)

    def _on_covered(self):
        self.client.clear()
        self._hide_windows()
        self.visiting = False

    def _on_revived(self):
        self.dead = False
        self._schedule_next_visit()

    def _shut_down(self):
        self.director.end_run()
        self.mixer.close()
        shutdown.force_shutdown()
        QTimer.singleShot(10_000, self.qapp.quit)

    def _check_visit_due(self):
        if self.visiting or self.dead or self._now() < self.next_visit_at:
            return

        if self._blocked() or (self.away and self.config.beyond_the_game):
            self.next_visit_at = self._now() + 3.0

            return

        self._begin_visit()

    def _close_app(self, entry_id: str) -> bool:
        closed = force.close(entry_id)
        if closed:
            self.crumble_sound.play()

        return closed

    def _check_orders(self):
        if not self.config.can_watch or not self.director.orders or self._now() < self.next_order_check_at:
            return

        self.next_order_check_at = self._now() + GLANCE_INTERVAL
        checkup = self.director.check_orders(force.open_apps())
        busy = (
            self.visiting
            or self.dead
            or self.settings_window.isVisible()
            or watch.idle_time() > AFK_TIMEOUT
            or watch.locked()
        )
        if checkup is None or busy:
            return

        closing = False
        if self._fullscreen():
            front = watch.glance()
            front_app = watch_questions.recognise(front) if front is not None else None
            closing = self.config.can_close_apps and not self.director.is_order_spent(checkup.entry_id)
            if not closing or front_app is None or front_app.entry_id != checkup.entry_id:
                return

        self.start_checkup(checkup, closing)

    def _button_rects(self):
        if not self.gui.container.visible:
            return []

        container = self.gui.container.position
        offset_x = container.x_scale * self.layout.width + container.x_offset
        offset_y = container.y_scale * self.layout.height + container.y_offset
        buttons, _popups = self.layout.answers_layout(self.gui)
        rest = self.layout.answers_rest_rects(self.gui)
        rects = []
        for button, rect in buttons:
            if not self.client.can_click(button):
                continue

            if button in self.hovered_buttons:
                rect = rect.united(rest[button])

            rects.append((button, rect.translated(offset_x, offset_y)))

        return rects

    def _top_button_at(self, point):
        hits = [button for button, rect in self._button_rects() if rect.contains(point)]
        if not hits:
            return None

        return max(hits, key=lambda button: (round(button.z_index), button.index))

    def _update_hover(self, rects):
        cursor = QCursor.pos()
        point = QPointF(cursor.x() - self.screen_geometry.x(), cursor.y() - self.screen_geometry.y())
        inside = {button for button, rect in rects if rect.contains(point)} if self.client.hover_enabled else set()
        left = [button for button in self.gui.buttons if button in self.hovered_buttons and button not in inside]
        entered = [button for button in self.gui.buttons if button in inside and button not in self.hovered_buttons]
        self.hovered_buttons = inside

        for button in left:
            self.client.on_mouse_leave(button)

        for button in entered:
            self.client.on_mouse_enter(button)

    def _on_press(self, point):
        self.pressed_button = self._top_button_at(point)

    def _on_release(self, point):
        button = self._top_button_at(point)
        if button is not None and button is self.pressed_button:
            for handler in button.remove_click_handlers():
                scheduler.defer(handler)

        self.pressed_button = None

    def _hide_windows(self):
        self.overlay.repaint()
        self.overlay.hide()
        self.click_window.hide()
        self.windows_shown = False
        self.hovered_buttons = set()
        self.timer.setInterval(50)

    def _glance(self):
        window = watch.glance()
        topic = self.director.event_topic(window)
        came_to_front = topic != self.front_topic
        self.front_topic = topic
        if window is None:
            return

        self.director.add_usage(window, GLANCE_INTERVAL)
        if topic is None or not came_to_front or self.visiting or self.dead or self.settings_window.isVisible():
            return

        if not self._fullscreen() and self.director.can_event_visit(window):
            self._begin_visit(window)

    def _watch_share(self, idle_time):
        now = self._now()
        check = self.pending_share_check
        if check is not None and check.done():
            self.pending_share_check = None
            sharing = check.result()
            self.share_started = sharing and (self.share_started or self.sharing is False)
            self.sharing = sharing

        if self.visiting or self.dead or self.settings_window.isVisible() or watch.locked():
            self.sharing = None
            self.share_started = False

            return

        if self.share_started and not self._fullscreen():
            self.share_started = False
            if self.director.can_share_visit():
                self._begin_visit(share=True)

                return

        if self.pending_share_check is not None or now < self.next_share_check_at:
            return

        self.next_share_check_at = now + SHARE_CHECK_INTERVAL
        if idle_time > AFK_TIMEOUT or not self.director.can_share_visit():
            self.sharing = None
            self.share_started = False

            return

        self.pending_share_check = Future()
        threading.Thread(target=_check_sharing, args=(self.pending_share_check,), daemon=True).start()

    def _pull_back(self, now: float) -> None:
        entry_id = self.director.asked_entry
        asking = self.client.asking and self.client.on_screen
        if not self.config.can_use_pc or entry_id is None or not asking or now < self.next_pull_back_at:
            return

        if watch.locked():
            return

        self.next_pull_back_at = now + PULL_BACK_INTERVAL
        if force.bring_back(entry_id):
            self.client.say_pulled_back()

    def _check_bedtime(self, idle_time: float) -> None:
        lock_at = self.director.lock_at
        wall_now = time.time()
        if lock_at is None or wall_now < lock_at <= wall_now + 15 * 60:
            return

        stopped_using = idle_time > AFK_TIMEOUT or watch.locked()
        if not self.config.can_use_pc or stopped_using or abs(wall_now - lock_at) > 15 * 60:
            self.director.stop_bedtime()

            return

        if self.visiting or self.dead or self.settings_window.isVisible() or self._fullscreen():
            return

        self._queue_command(self.director.build_bedtime())

    def _check_notification(self, now: float, idle_time: float) -> None:
        if not self.config.beyond_the_game or not self.tray.supportsMessages():
            return

        if self.next_notification_at is None:
            self.next_notification_at = now + random.uniform(10 * 60, 90 * 60)

        if now < self.next_notification_at:
            return

        visit_near = now - self.visit_ended_at < 60 or self.next_visit_at - now < 60
        busy = self.visiting or self.dead or self.settings_window.isVisible() or visit_near
        if busy or idle_time > AFK_TIMEOUT or watch.locked() or self._fullscreen():
            self.next_notification_at = now + 3.0

            return

        line = self.director.draw_notification()
        if line is None:
            self.next_notification_at = now + 30 * 60

            return

        self.next_notification_at = now + random.uniform(45 * 60, 3 * 60 * 60)
        self.tray.showMessage("Una", line, self.tray_icons[self.director.mood], 8000)

    def _check_after_quit(self) -> None:
        saved = read_json(self.director.save_path)
        if isinstance(saved, dict) and saved.get("running") is True:
            self.tray.hide()
            self.qapp.quit()

            return

        now = self._now()
        if self.after_quit_sent or now < self.after_quit_at:
            return

        if now - self.after_quit_at > 10 * 60:
            self.qapp.quit()

            return

        if watch.idle_time() > AFK_TIMEOUT or watch.locked() or self._fullscreen():
            return

        self.after_quit_sent = True
        mood = self.director.mood
        self.tray = QSystemTrayIcon(self.tray_icons[mood], self.qapp)
        self.tray.setToolTip("Una")
        self.tray.show()
        self.tray.showMessage("Una", random.choice(her_pc.AFTER_QUIT_NOTIFICATIONS), self.tray_icons[mood], 8000)

        def leave():
            self.tray.hide()
            self.qapp.quit()

        QTimer.singleShot(10_000, leave)

    def _wait_after_quit(self) -> None:
        self.director.end_run()
        self.qapp.aboutToQuit.disconnect(self.director.end_run)
        self.timer.stop()
        self.overlay.hide()
        self.click_window.hide()
        self.settings_window.hide()
        self.server.close()
        self.after_quit_at = self._now() + random.uniform(2 * 60, 4 * 60)
        self.after_quit_timer.start(2000)

    def _check_back(self, idle_time, away_time):
        now = self._now()
        locked_time = now - self.locked_at if self.locked_at is not None else 0.0
        if idle_time >= AWAY_TIME or away_time >= AWAY_TIME or locked_time >= AWAY_TIME:
            self.away = True
            self.director.drop_sleep_claims()

        used_since_unlock = self.locked_at is None and idle_time < now - self.unlocked_at
        if self.away and idle_time < 1 and used_since_unlock:
            self.away = False
            if not self.visiting:
                self.back = True
                self.next_visit_at = now + random.uniform(5, 15)

    def _tick(self):
        now = self._now()
        delta = min(0.1, now - self.last_tick_at)
        self.last_tick_at = now
        wall_now = time.time()
        away_time = wall_now - self.last_wall_at
        self.last_wall_at = wall_now
        if away_time >= AWAY_TIME:
            self.director.add_time_away(away_time)

        idle_time = watch.idle_time()
        locked = watch.locked()
        if locked and self.locked_at is None:
            self.locked_at = now
        elif not locked and self.locked_at is not None:
            self.locked_at = None
            self.unlocked_at = now

        if self.config.beyond_the_game:
            self._check_back(idle_time, away_time)

        if self.config.can_watch and idle_time <= AFK_TIMEOUT and not locked:
            self.director.add_active_time(delta)
            if now >= self.next_glance_at:
                self.next_glance_at = now + GLANCE_INTERVAL
                self._glance()

        if locked and not self.dead and self.client.on_screen and not self.client.attacking:
            self.client.leave_quietly()

        self._watch_share(idle_time)
        self._check_orders()
        self._pull_back(now)
        self._check_bedtime(idle_time)
        self._check_notification(now, idle_time)
        if self.pending is not None:
            self._start_pending_visit(self.pending)
        else:
            self._check_visit_due()

        scheduler.step(now)
        tween_service.step(now)
        self.client.update(delta)
        self.mixer.poll()

        mood = self.director.mood
        if mood != self.tray_mood:
            self.tray_mood = mood
            self.tray.setIcon(self.tray_icons[mood])

        beyond = self.config.beyond_the_game
        if beyond and self.director.killed:
            tooltip = visit.TRAY_TOOLTIPS["Killed"]
        elif beyond and self.director.wants_app_closed():
            tooltip = visit.TRAY_TOOLTIPS["Order"]
        elif beyond and mood == "Enraged":
            tooltip = visit.TRAY_TOOLTIPS["Enraged"]
        else:
            tooltip = "Una"

        if tooltip != self.tray_tooltip:
            self.tray_tooltip = tooltip
            self.tray.setToolTip(tooltip)

        if self.gui.container.visible or self.gui.dialogue_box.visible or self.gui.flash_container.visible:
            rects = [] if self.dead else self._button_rects()
            self._update_hover(rects)
            if not self.windows_shown:
                self.overlay.show()
                self.windows_shown = True
                self.timer.setInterval(FRAME_INTERVAL)

            clickable = self.click_window.set_button_rects([rect for _, rect in rects])
            if clickable != self.click_window.isVisible():
                self.click_window.setVisible(clickable)
                if clickable and not self.settings_window.isVisible():
                    self.click_window.raise_()

            raise_due = now - self.raised_at >= RAISE_INTERVAL
            if UNMANAGED and raise_due and not locked and not self.settings_window.isVisible():
                self.raised_at = now
                self.overlay.raise_()
                if clickable:
                    self.click_window.raise_()

            self.overlay.update()
        elif self.windows_shown:
            self._hide_windows()

    def open_settings(self) -> None:
        if not self.dead:
            if not self.settings_window.isVisible():
                self.mixer.refresh()

            self.settings_window.open()

    def call_her(self) -> None:
        if self._can_call():
            self.called = True
            self._begin_visit()

    def start_checkup(self, checkup: Checkup, closing: bool = False) -> None:
        if self.visiting or self.dead:
            return

        self._move_to_chosen_screen()
        self.visiting = True
        self.director.decay_stats()
        theme = data.THEMES[self.director.mood]
        self._queue(PendingVisit(theme=theme, give_up_at=self._now() + 5.0, checkup=checkup, closing=closing))

    def say_goodbye(self) -> None:
        if self.dead or not self.config.beyond_the_game:
            self.quit()

            return

        if self.leaving:
            self.director.cut_off_goodbye()
            self.quit()

            return

        on_screen = self.client.on_screen
        self.director.decay_stats()
        mood = self.client.mood if on_screen else self.director.mood
        if (on_screen or not self.visiting) and self.director.refuses_quit(mood):
            if on_screen:
                self.client.refuse_quit()
            else:
                self._queue_command(self.director.build_refusal())

            return

        self.leaving = True
        if self.client.on_screen:
            self.saying_goodbye = True
            self.client.say_goodbye()
        elif not self.visiting or self.pending is not None:
            self._start_goodbye()

    def play_death_screen(self, shut_down: bool) -> None:
        self.dead = True
        character = "Boone" if self.config.beyond_the_game else self.config.character
        self.death_screen.play(self.screen_geometry, character, self.config.boone_name, shut_down)

    def quit(self) -> None:
        self.mixer.close()
        self.tray.hide()
        if self.leaving and self.config.beyond_the_game and not self.dead and self.tray.supportsMessages():
            self._wait_after_quit()

            return

        self.qapp.quit()
