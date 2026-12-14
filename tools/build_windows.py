# // stdlib
from pathlib import Path
import subprocess
import sys
import os

# // modules
from freeze import ROOT, freeze

# // constants
ISCC_PATHS = [
    Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "Inno Setup 6" / "ISCC.exe",
    Path(os.environ.get("ProgramFiles(x86)", "")) / "Inno Setup 6" / "ISCC.exe",
]

# // api


def build() -> None:
    iscc = next((path for path in ISCC_PATHS if path.exists()), None)
    if iscc is None:
        sys.exit("build: couldnt find inno setup 6")

    freeze("una.spec")
    subprocess.run([str(iscc), "/Q", str(ROOT / "packaging" / "una.iss")], check=True)

    print("built", ROOT / "dist" / "Una-Setup.exe")
