# // stdlib
import subprocess
import shutil
import os

# // modules
from freeze import ROOT, freeze

# // constants
ICON_SIDES = {
    "16x16": 16,
    "16x16@2x": 32,
    "32x32": 32,
    "32x32@2x": 64,
    "128x128": 128,
    "128x128@2x": 256,
    "256x256": 256,
}

# // api


def build() -> None:
    icon_folder = ROOT / "build" / "Una.iconset"
    shutil.rmtree(icon_folder, ignore_errors=True)
    icon_folder.mkdir(parents=True)
    for name, side in ICON_SIDES.items():
        subprocess.run(
            [
                "sips",
                "-z",
                str(side),
                str(side),
                str(ROOT / "assets" / "icon.png"),
                "--out",
                str(icon_folder / f"icon_{name}.png"),
            ],
            check=True,
            capture_output=True,
        )

    subprocess.run(["iconutil", "-c", "icns", str(icon_folder), "-o", str(ROOT / "build" / "Una.icns")], check=True)
    freeze("una-mac.spec")

    app = ROOT / "dist" / "Una.app"
    while dangling := [path for path in app.rglob("*") if path.is_symlink() and not path.exists()]:
        for path in dangling:
            print("dropped a link to nothing:", path.relative_to(app))
            path.unlink()

    subprocess.run(["codesign", "--force", "--deep", "--sign", "-", str(app)], check=True)
    subprocess.run(["codesign", "--verify", "--deep", "--strict", "--verbose=2", str(app)], check=True)

    disk_folder = ROOT / "build" / "dmg"
    shutil.rmtree(disk_folder, ignore_errors=True)
    disk_folder.mkdir(parents=True)
    shutil.copytree(app, disk_folder / "Una.app", symlinks=True)
    os.symlink("/Applications", disk_folder / "Applications")
    subprocess.run(
        [
            "hdiutil",
            "create",
            "-quiet",
            "-volname",
            "Una",
            "-srcfolder",
            str(disk_folder),
            "-ov",
            "-format",
            "UDZO",
            str(ROOT / "dist" / "Una.dmg"),
        ],
        check=True,
    )

    print("built", ROOT / "dist" / "Una.dmg")
