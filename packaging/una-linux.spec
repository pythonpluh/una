# // stdlib
from pathlib import Path

ROOT = Path(SPECPATH).parent

# // constants
UNUSED_FILES = (
    "_sounddevice_data/",
    "PySide6/Qt/lib/libQt6Pdf",
    "PySide6/Qt/lib/libQt6Qml",
    "PySide6/Qt/lib/libQt6Quick",
    "PySide6/Qt/lib/libQt6VirtualKeyboard",
    "PySide6/Qt/translations/",
    "PySide6/Qt/plugins/generic/",
    "PySide6/Qt/plugins/iconengines/",
    "PySide6/Qt/plugins/networkinformation/",
    "PySide6/Qt/plugins/platforminputcontexts/",
    "PySide6/Qt/plugins/imageformats/libqgif",
    "PySide6/Qt/plugins/imageformats/libqicns",
    "PySide6/Qt/plugins/imageformats/libqjpeg",
    "PySide6/Qt/plugins/imageformats/libqpdf",
    "PySide6/Qt/plugins/imageformats/libqsvg",
    "PySide6/Qt/plugins/imageformats/libqtga",
    "PySide6/Qt/plugins/imageformats/libqtiff",
    "PySide6/Qt/plugins/imageformats/libqwbmp",
    "PySide6/Qt/plugins/imageformats/libqwebp",
    "PySide6/Qt/plugins/platforms/libqeglfs",
    "PySide6/Qt/plugins/platforms/libqlinuxfb",
    "PySide6/Qt/plugins/platforms/libqminimal",
    "PySide6/Qt/plugins/platforms/libqvnc",
    "PySide6/Qt/plugins/platforms/libqvkkhrdisplay",
    "PySide6/Qt/plugins/tls/libqcertonlybackend",
)

# // build

analysis = Analysis(
    [str(ROOT / "run.pyw")],
    hiddenimports=["una.__main__", "PySide6.QtDBus"],
    datas=[(str(ROOT / "assets"), "assets")],
    excludes=[
        "tkinter",
        "_tkinter",
        "comtypes",
        "winrt",
        "una.watch.win32",
        "una.force.win32",
        "una.settings.startup.win32",
        "una.watch.mac",
        "una.force.mac",
        "una.settings.startup.mac",
    ],
)
analysis.binaries = [entry for entry in analysis.binaries if not Path(entry[0]).as_posix().startswith(UNUSED_FILES)]
analysis.datas = [entry for entry in analysis.datas if not Path(entry[0]).as_posix().startswith(UNUSED_FILES)]
pyz = PYZ(analysis.pure)
exe = EXE(pyz, analysis.scripts, [], exclude_binaries=True, name="Una", console=False, strip=False, upx=False)
coll = COLLECT(exe, analysis.binaries, analysis.datas, name="Una", strip=False, upx=False)
