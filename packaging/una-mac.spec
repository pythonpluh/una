# // stdlib
from pathlib import Path
import sys

ROOT = Path(SPECPATH).parent
sys.path.insert(0, str(ROOT))

# // modules
from una.settings.startup.mac import BUNDLE_ID
from una import VERSION

# // constants
UNUSED_FILES = (
    "PySide6/Qt/lib/QtPdf",
    "PySide6/Qt/lib/QtQml",
    "PySide6/Qt/lib/QtQuick",
    "PySide6/Qt/lib/QtVirtualKeyboard",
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
    "PySide6/Qt/plugins/imageformats/libqmacheif",
    "PySide6/Qt/plugins/imageformats/libqmacjp2",
    "PySide6/Qt/plugins/platforms/libqminimal",
    "PySide6/Qt/plugins/platforms/libqoffscreen",
    "PySide6/Qt/plugins/tls/libqcertonlybackend",
)

# // build

analysis = Analysis(
    [str(ROOT / "run.pyw")],
    hiddenimports=["una.__main__"],
    datas=[(str(ROOT / "assets"), "assets")],
    excludes=[
        "tkinter",
        "_tkinter",
        "comtypes",
        "winrt",
        "PySide6.QtDBus",
        "una.watch.win32",
        "una.watch.linux",
        "una.force.win32",
        "una.force.linux",
        "una.settings.startup.win32",
        "una.settings.startup.linux",
        "una.watch.atspi",
        "jeepney",
    ],
)
analysis.binaries = [entry for entry in analysis.binaries if not Path(entry[0]).as_posix().startswith(UNUSED_FILES)]
analysis.datas = [entry for entry in analysis.datas if not Path(entry[0]).as_posix().startswith(UNUSED_FILES)]
pyz = PYZ(analysis.pure)
exe = EXE(
    pyz,
    analysis.scripts,
    [],
    exclude_binaries=True,
    name="Una",
    console=False,
    strip=False,
    upx=False,
    target_arch="arm64",
)
coll = COLLECT(exe, analysis.binaries, analysis.datas, name="Una", strip=False, upx=False)
app = BUNDLE(
    coll,
    name="Una.app",
    icon=str(ROOT / "build" / "Una.icns"),
    bundle_identifier=BUNDLE_ID,
    version=VERSION,
    info_plist={
        "CFBundleName": "Una",
        "CFBundleDisplayName": "Una",
        "CFBundleShortVersionString": VERSION,
        "CFBundleVersion": VERSION,
        "LSUIElement": True,
        "LSMinimumSystemVersion": "14.0",
        "NSHighResolutionCapable": True,
        "NSAppleEventsUsageDescription": "Una shuts down your Mac when you lose, if Let Her Shut Down My Mac is on.",
        "NSDesktopFolderUsageDescription": "Una looks at the names of the files on your desktop, if Let Her Watch Me is on.",
    },
)
