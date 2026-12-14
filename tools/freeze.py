# // stdlib
from pathlib import Path
import subprocess
import sys

# // constants
ROOT = Path(__file__).resolve().parent.parent

# // api


def freeze(spec: str) -> None:
    subprocess.run(
        [
            sys.executable,
            "-m",
            "PyInstaller",
            str(ROOT / "packaging" / spec),
            "--noconfirm",
            "--clean",
            "--log-level",
            "WARN",
            "--distpath",
            str(ROOT / "dist"),
            "--workpath",
            str(ROOT / "build"),
        ],
        check=True,
    )
