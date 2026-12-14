# // stdlib
from pathlib import Path
import threading
import logging
import time
import sys
import io

# // packages
import sounddevice
import numpy as np
import soundfile

# // modules
from .roblox import Signal

# // constants
LONG_CLIP_DURATION = 12.0
MAX_LONG_CLIPS = 2
STALL_TIME = 2.0
RETRY_TIME = 5.0
LINUX = sys.platform == "linux"
LATENCY = "low" if sys.platform == "win32" else 0.1 if LINUX else "high"

# // types


class Clip:
    __slots__ = ("samples", "rate", "length", "scale", "long")

    def __init__(self, samples: np.ndarray, rate: int):
        self.rate = rate
        self.length = samples.shape[0] / rate
        self.long = self.length > LONG_CLIP_DURATION
        if self.long:
            self.samples = np.ascontiguousarray(np.clip(samples, -1, 1) * 32767).astype(np.int16)
            self.scale = 1.0 / 32767
        else:
            self.samples = np.ascontiguousarray(samples, dtype=np.float32)
            self.scale = 1.0


class Voice:
    __slots__ = ("clip", "position", "step", "volume", "last_volume", "looped", "done", "sound")

    def __init__(self, clip: Clip, output_rate: int, sound: "Sound"):
        self.clip = clip
        self.position = 0.0
        self.step = clip.rate / output_rate
        self.volume = 1.0
        self.last_volume = None
        self.looped = sound.looped
        self.done = False
        self.sound = sound


# // state

log = logging.getLogger(__name__)

# // functions


def _strip_id3(raw):
    while raw[:3] == b"ID3" and len(raw) > 10:
        size = (raw[6] & 0x7F) << 21 | (raw[7] & 0x7F) << 14 | (raw[8] & 0x7F) << 7 | (raw[9] & 0x7F)
        raw = raw[10 + size + (10 if raw[5] & 0x10 else 0) :]

    return raw


def _read(samples, indexes):
    whole = indexes.astype(np.int64)
    fraction = (indexes - whole).astype(np.float32)[:, None]

    return samples[whole] * (1 - fraction) + samples[whole + 1] * fraction


# // api


class Mixer:
    def __init__(self, folder: Path, master: float, rate: int = 48000):
        self.folder = folder
        self.master = master
        self.rate = rate
        self.clips = {}
        self.voices = []
        self.lock = threading.Lock()
        self.finished = []
        self.loading = {}
        self.loaded = []
        self.long_clips = []

        self.stream = None
        self.follows_device = True
        self.mixed_at = time.monotonic()
        self.retry_at = 0.0
        self.open_failed = False
        if sys.platform != "win32":
            sys.setswitchinterval(0.001)

        self._open()

    def _open(self) -> None:
        try:
            stream = sounddevice.OutputStream(
                samplerate=self.rate,
                channels=2,
                dtype="float32",
                blocksize=0,
                latency=LATENCY,
                callback=self._mix,
            )
            stream.start()
        except sounddevice.PortAudioError:
            if not self.open_failed:
                log.warning("audio: couldnt open the output device")

            self.open_failed = True

            return

        self.open_failed = False
        self.mixed_at = time.monotonic()
        self.stream = stream

    def _reopen(self) -> None:
        stream, self.stream = self.stream, None
        if stream is not None:
            try:
                stream.abort()
                stream.close()
            except sounddevice.PortAudioError:
                pass

        try:
            sounddevice._terminate()
            sounddevice._initialize()
        except sounddevice.PortAudioError:
            log.warning("audio: couldnt look for output devices again")

        self._open()

    def refresh(self) -> None:
        with self.lock:
            busy = bool(self.voices)

        if self.follows_device and not LINUX and not busy:
            self._reopen()

    def _decode(self, path):
        raw = _strip_id3((self.folder / path).read_bytes())
        samples, rate = soundfile.read(io.BytesIO(raw), dtype="float32", always_2d=True)
        if samples.shape[1] == 1:
            samples = np.repeat(samples, 2, axis=1)
        elif samples.shape[1] > 2:
            samples = samples[:, :2]

        return Clip(samples, rate)

    def _store(self, path, clip):
        self.clips[path] = clip
        if not clip.long:
            return

        if path in self.long_clips:
            self.long_clips.remove(path)

        self.long_clips.append(path)
        with self.lock:
            playing = {voice.clip for voice in self.voices}

        while len(self.long_clips) > MAX_LONG_CLIPS:
            oldest = next(
                (other for other in self.long_clips if self.clips.get(other) not in playing and other != path),
                None,
            )
            if oldest is None:
                break

            self.long_clips.remove(oldest)
            self.clips.pop(oldest, None)

    def _store_loaded(self):
        while self.loaded:
            path, clip = self.loaded.pop(0)
            self._store(path, clip)

    def _mix(self, out, frames, _time, _status):
        self.mixed_at = time.monotonic()
        out.fill(0)
        with self.lock:
            voices = list(self.voices)

        ended = []
        for voice in voices:
            samples = voice.clip.samples
            last = samples.shape[0] - 1
            looped = voice.looped and last >= 2
            fade = min(int(0.05 * voice.clip.rate), last // 2) if looped else 0
            body = last - fade
            indexes = voice.position + np.arange(frames, dtype=np.float64) * voice.step
            if looped:
                indexes = np.where(indexes >= last, fade + (indexes - fade) % body, indexes)

            playable = int((indexes < last).sum())
            if playable > 0:
                mixed = _read(samples, indexes[:playable])
                tail = indexes[:playable] >= body
                if looped and tail.any():
                    head_indexes = indexes[:playable][tail] - body
                    weight = (head_indexes / fade).astype(np.float32)[:, None]
                    mixed[tail] = mixed[tail] * (1 - weight) + _read(samples, head_indexes) * weight

                if voice.clip.scale != 1.0:
                    mixed *= voice.clip.scale

                start_volume = voice.volume if voice.last_volume is None else voice.last_volume
                if start_volume != voice.volume:
                    out[:playable] += (
                        mixed * np.linspace(start_volume, voice.volume, playable, dtype=np.float32)[:, None]
                    )
                else:
                    out[:playable] += mixed * voice.volume

                voice.last_volume = voice.volume

            voice.position += frames * voice.step
            if looped and voice.position >= last:
                voice.position = fade + (voice.position - fade) % body
            elif voice.position >= last:
                voice.done = True
                ended.append(voice)

        out *= self.master
        np.clip(out, -1.0, 1.0, out=out)
        if ended:
            with self.lock:
                for voice in ended:
                    if voice in self.voices:
                        self.voices.remove(voice)

                self.finished.extend(ended)

    def clip(self, path: str) -> Clip | None:
        if path in self.clips:
            clip = self.clips[path]
            if clip.long and path in self.long_clips:
                self.long_clips.remove(path)
                self.long_clips.append(path)

            return clip

        thread = self.loading.get(path)
        if thread is not None:
            thread.join()
            self._store_loaded()

            return self.clips.get(path)

        clip = self._decode(path)
        self._store(path, clip)

        return clip

    def prepare(self, path: str) -> None:
        if path in self.clips or path in self.loading:
            return

        def decode():
            self.loaded.append((path, self._decode(path)))
            self.loading.pop(path, None)

        thread = threading.Thread(target=decode, daemon=True)
        self.loading[path] = thread
        thread.start()

    def is_ready(self, path: str) -> bool:
        self._store_loaded()

        return path not in self.loading

    def start(self, sound: "Sound") -> Voice | None:
        clip = sound.clip
        if clip is None or self.stream is None:
            return None

        voice = Voice(clip, self.rate, sound)
        voice.step = clip.rate / self.rate * sound.playback_speed
        voice.position = max(0.0, sound.start_position * clip.rate)
        voice.volume = sound.volume
        with self.lock:
            self.voices.append(voice)

        return voice

    def stop(self, voice: Voice) -> None:
        with self.lock:
            if voice in self.voices:
                self.voices.remove(voice)

    def _check_stream(self) -> None:
        stream = self.stream
        now = time.monotonic()
        if not self.follows_device or stream is None or now < self.retry_at:
            return

        if not stream.active or now - self.mixed_at > STALL_TIME:
            log.warning("audio: the output device stopped, opening it again")
            self.retry_at = now + RETRY_TIME
            self._reopen()

    def poll(self) -> None:
        self._check_stream()
        self._store_loaded()
        with self.lock:
            finished, self.finished = self.finished, []

        for voice in finished:
            sound = voice.sound
            if sound.voice is voice:
                sound.voice = None
                sound.ended.fire()

    def sound(self, path: str, volume: float = 0.5, looped: bool = False) -> "Sound":
        return Sound(self, path, volume, looped=looped)

    def close(self) -> None:
        if self.stream is not None:
            self.stream.stop()
            self.stream.close()


class Sound:
    def __init__(self, mixer: Mixer, path: str, volume: float = 0.5, playback_speed: float = 1.0, looped: bool = False):
        self.mixer = mixer
        self.path = path
        self._volume = volume
        self.playback_speed = playback_speed
        self.looped = looped
        self.voice = None
        self.start_position = 0.0
        self.ended = Signal()

    @property
    def clip(self) -> Clip | None:
        return self.mixer.clip(self.path)

    @property
    def volume(self) -> float:
        return self._volume

    @volume.setter
    def volume(self, volume: float) -> None:
        self._volume = max(0.0, float(volume))
        if self.voice is not None:
            self.voice.volume = self._volume

    @property
    def playing(self) -> bool:
        return self.voice is not None and not self.voice.done

    @property
    def time_position(self) -> float:
        if self.voice is not None and self.clip:
            return self.voice.position / self.clip.rate

        return self.start_position

    @time_position.setter
    def time_position(self, time: float) -> None:
        time = max(0.0, float(time))
        self.start_position = time
        if self.voice is not None and self.clip:
            self.voice.position = time * self.clip.rate

    def clone(self) -> "Sound":
        return Sound(self.mixer, self.path, self._volume, self.playback_speed, self.looped)

    def play(self) -> None:
        if self.voice is not None:
            self.mixer.stop(self.voice)

        self.voice = self.mixer.start(self)
        self.start_position = 0.0
        if self.voice is None:
            self.ended.fire()

    def stop(self) -> None:
        if self.voice is not None:
            self.mixer.stop(self.voice)
            self.voice = None

        self.start_position = 0.0
