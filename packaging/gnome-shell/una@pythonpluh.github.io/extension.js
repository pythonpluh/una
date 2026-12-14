import Gio from 'gi://Gio';
import GLib from 'gi://GLib';
import Meta from 'gi://Meta';
import Shell from 'gi://Shell';
import St from 'gi://St';

import {Extension} from 'resource:///org/gnome/shell/extensions/extension.js';

const UNA = '/opt/una/Una';
const SHELL_INTERFACE = `
<node>
    <interface name="una.Shell">
        <method name="Windows">
            <arg type="s" direction="out" name="windows"/>
        </method>
        <method name="Clipboard">
            <arg type="s" direction="out" name="text"/>
        </method>
        <method name="Close">
            <arg type="s" direction="in" name="id"/>
        </method>
        <method name="Activate">
            <arg type="s" direction="in" name="id"/>
            <arg type="b" direction="out" name="found"/>
        </method>
        <method name="Capture">
            <arg type="s" direction="in" name="id"/>
            <arg type="ay" direction="out" name="png"/>
        </method>
    </interface>
</node>`;

Gio._promisify(Shell.Screenshot, 'composite_to_stream');

function findWindow(id) {
    return global.display.list_all_windows().find(window => String(window.get_id()) === id) ?? null;
}

function shownWindows() {
    const focused = global.display.focus_window;
    const normal = global.display.list_all_windows().filter(
        window => window.get_window_type() === Meta.WindowType.NORMAL && !window.skip_taskbar);
    const windows = global.display.sort_windows_by_stacking(normal).reverse().map(window => {
        const frame = window.get_frame_rect();

        return {
            id: String(window.get_id()),
            pid: window.get_pid(),
            title: window.get_title() ?? '',
            app_class: window.get_wm_class() ?? '',
            minimized: window.minimized,
            fullscreen: window.is_fullscreen(),
            rect: [frame.x, frame.y, frame.x + frame.width, frame.y + frame.height],
        };
    });

    return {
        active: focused ? String(focused.get_id()) : '',
        windows,
        width: global.stage.width,
    };
}

async function capture(window) {
    const actor = window.get_compositor_private();
    if (!actor || window.minimized)
        return new Uint8Array();

    const frame = window.get_frame_rect();
    const buffer = window.get_buffer_rect();
    const scale = actor.get_resource_scale();
    const stream = Gio.MemoryOutputStream.new_resizable();
    await Shell.Screenshot.composite_to_stream(
        actor.paint_to_content(null).get_texture(),
        (frame.x - buffer.x) * scale, (frame.y - buffer.y) * scale,
        frame.width * scale, frame.height * scale,
        scale, null, 0, 0, 1, stream);
    stream.close(null);

    return stream.steal_as_bytes().toArray();
}

function answerUna(invocation, answer) {
    Gio.DBus.session.call(
        'org.freedesktop.DBus', '/org/freedesktop/DBus', 'org.freedesktop.DBus',
        'GetConnectionUnixProcessID', new GLib.Variant('(s)', [invocation.get_sender()]),
        null, Gio.DBusCallFlags.NONE, -1, null,
        async (connection, result) => {
            let exe = '';
            try {
                const [pid] = connection.call_finish(result).deepUnpack();
                exe = GLib.file_read_link(`/proc/${pid}/exe`);
            } catch {
                exe = '';
            }

            if (exe !== UNA) {
                invocation.return_dbus_error('org.freedesktop.DBus.Error.AccessDenied', 'only una can ask');
                return;
            }

            try {
                invocation.return_value(await answer());
            } catch (error) {
                invocation.return_dbus_error('org.freedesktop.DBus.Error.Failed', String(error));
            }
        });
}

class UnaShell {
    WindowsAsync(_parameters, invocation) {
        answerUna(invocation, () => new GLib.Variant('(s)', [JSON.stringify(shownWindows())]));
    }

    ClipboardAsync(_parameters, invocation) {
        answerUna(invocation, () => new Promise(resolve => {
            const clipboard = St.Clipboard.get_default();
            if (clipboard.get_mimetypes(St.ClipboardType.CLIPBOARD).includes('x-kde-passwordManagerHint')) {
                resolve(new GLib.Variant('(s)', ['']));
                return;
            }

            clipboard.get_text(St.ClipboardType.CLIPBOARD, (_clipboard, text) => {
                resolve(new GLib.Variant('(s)', [text ?? '']));
            });
        }));
    }

    CloseAsync([id], invocation) {
        answerUna(invocation, () => {
            findWindow(id)?.delete(global.get_current_time());
            return null;
        });
    }

    ActivateAsync([id], invocation) {
        answerUna(invocation, () => {
            const window = findWindow(id);
            if (window) {
                window.unminimize();
                window.activate(global.display.get_current_time_roundtrip());
            }

            return new GLib.Variant('(b)', [window !== null]);
        });
    }

    CaptureAsync([id], invocation) {
        answerUna(invocation, async () => {
            const window = findWindow(id);
            const png = window ? await capture(window) : new Uint8Array();
            return new GLib.Variant('(ay)', [png]);
        });
    }
}

export default class UnaExtension extends Extension {
    enable() {
        this._shell = Gio.DBusExportedObject.wrapJSObject(SHELL_INTERFACE, new UnaShell());
        this._shell.export(Gio.DBus.session, '/una/Shell');
        this._nameId = Gio.bus_own_name_on_connection(
            Gio.DBus.session, 'una.Shell', Gio.BusNameOwnerFlags.NONE, null, null);
    }

    disable() {
        Gio.bus_unown_name(this._nameId);
        this._shell.unexport();
        this._shell = null;
    }
}
