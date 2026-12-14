# // stdlib
import subprocess
import shutil
import sys

# // modules
from freeze import ROOT, freeze

sys.path.insert(0, str(ROOT))
from una import VERSION

# // api


def build() -> None:
    if shutil.which("rpmbuild") is None:
        sys.exit("build: couldnt find rpmbuild")

    freeze("una-linux.spec")
    rpm_folder = ROOT / "build" / "rpm"
    shutil.rmtree(rpm_folder, ignore_errors=True)
    subprocess.run(
        [
            "rpmbuild",
            "-bb",
            "--quiet",
            "--define",
            f"_topdir {rpm_folder}",
            "--define",
            f"una_version {VERSION}",
            "--define",
            f"una_build {ROOT / 'dist' / 'Una'}",
            "--define",
            f"una_desktop {ROOT / 'packaging' / 'una.desktop'}",
            "--define",
            f"una_icon {ROOT / 'assets' / 'icon.png'}",
            "--define",
            f"una_extension {ROOT / 'packaging' / 'gnome-shell' / 'una@pythonpluh.github.io'}",
            str(ROOT / "packaging" / "rpm.spec"),
        ],
        check=True,
    )
    built = next((rpm_folder / "RPMS").glob("*/una-*.rpm"))
    shutil.copyfile(built, ROOT / "dist" / "Una.rpm")

    print("built", ROOT / "dist" / "Una.rpm")
