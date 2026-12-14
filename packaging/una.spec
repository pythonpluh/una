# // stdlib
from pathlib import Path
import sys

ROOT = Path(SPECPATH).parent
sys.path.insert(0, str(ROOT))

# // packages
from PyInstaller.utils.win32.versioninfo import (
    FixedFileInfo,
    StringFileInfo,
    StringStruct,
    StringTable,
    VarFileInfo,
    VarStruct,
    VSVersionInfo,
)
from comtypes.client import GetModule

# // modules
from una import VERSION

# // constants
VERSION_NUMBERS = (*(int(part) for part in VERSION.split(".")), 0)
UIA = GetModule("UIAutomationCore.dll")
UNUSED_FILES = (
    "_sounddevice_data/portaudio-binaries/libportaudio32bit",
    "_sounddevice_data/portaudio-binaries/libportaudio64bit-asio",
    "_sounddevice_data/portaudio-binaries/libportaudioarm64",
    "_sounddevice_data/portaudio-binaries/libportaudio.dylib",
    "libcrypto-3-x64.dll",
    "libssl-3-x64.dll",
    "PySide6/opengl32sw.dll",
    "PySide6/Qt6OpenGL.dll",
    "PySide6/Qt6Pdf.dll",
    "PySide6/Qt6Qml",
    "PySide6/Qt6Quick.dll",
    "PySide6/Qt6Svg.dll",
    "PySide6/Qt6VirtualKeyboard.dll",
    "PySide6/translations/",
    "PySide6/plugins/generic/",
    "PySide6/plugins/iconengines/",
    "PySide6/plugins/networkinformation/",
    "PySide6/plugins/platforminputcontexts/",
    "PySide6/plugins/imageformats/qgif",
    "PySide6/plugins/imageformats/qicns",
    "PySide6/plugins/imageformats/qjpeg",
    "PySide6/plugins/imageformats/qpdf",
    "PySide6/plugins/imageformats/qsvg",
    "PySide6/plugins/imageformats/qtga",
    "PySide6/plugins/imageformats/qtiff",
    "PySide6/plugins/imageformats/qwbmp",
    "PySide6/plugins/imageformats/qwebp",
    "PySide6/plugins/platforms/qdirect2d",
    "PySide6/plugins/platforms/qminimal",
    "PySide6/plugins/platforms/qoffscreen",
    "PySide6/plugins/tls/qcertonlybackend",
    "PySide6/plugins/tls/qopensslbackend",
)

# // build

analysis = Analysis(
    [str(ROOT / "run.pyw")],
    hiddenimports=["una.__main__", UIA.__name__],
    datas=[(str(ROOT / "assets"), "assets")],
    excludes=[
        "tkinter",
        "_tkinter",
        "PySide6.QtDBus",
        "una.watch.linux",
        "una.force.linux",
        "una.settings.startup.linux",
        "una.watch.mac",
        "una.force.mac",
        "una.settings.startup.mac",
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
    icon=str(ROOT / "assets" / "icon.ico"),
    version=VSVersionInfo(
        ffi=FixedFileInfo(filevers=VERSION_NUMBERS, prodvers=VERSION_NUMBERS),
        kids=[
            StringFileInfo(
                [
                    StringTable(
                        "040904B0",
                        [
                            StringStruct("CompanyName", "DOGMA"),
                            StringStruct("FileDescription", "Una"),
                            StringStruct("InternalName", "Una"),
                            StringStruct("OriginalFilename", "Una.exe"),
                            StringStruct("ProductName", "Una"),
                        ],
                    )
                ]
            ),
            VarFileInfo([VarStruct("Translation", [1033, 1200])]),
        ],
    ),
    console=False,
    upx=False,
)
coll = COLLECT(exe, analysis.binaries, analysis.datas, name="Una", upx=False)
