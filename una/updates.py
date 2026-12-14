# // stdlib
import urllib.request
import urllib.error
import http.client
import threading
import logging
import json
import sys

# // packages
from PySide6.QtCore import QObject, Signal

# // modules
from . import VERSION

# // constants
LATEST_RELEASE_URL = "https://api.github.com/repos/pythonpluh/una/releases/latest"
RELEASE_PAGE_URL = "https://github.com/pythonpluh/una/releases/latest"
INSTALLER = "Una-Setup.exe" if sys.platform == "win32" else "Una.dmg" if sys.platform == "darwin" else "Una.rpm"

# // state

log = logging.getLogger(__name__)

# // functions


def _version_numbers(version):
    return tuple(int(part) for part in version.split("."))


# // api


class UpdateCheck(QObject):
    found = Signal(str)

    def _run(self):
        request = urllib.request.Request(
            LATEST_RELEASE_URL,
            headers={"User-Agent": "una-update-check", "Accept": "application/vnd.github+json"},
        )
        try:
            with urllib.request.urlopen(request, timeout=10) as response:
                release = json.load(response)
        except (OSError, ValueError, http.client.HTTPException) as error:
            if isinstance(error, urllib.error.HTTPError):
                error.close()
            log.debug("updates: couldnt read the latest release")

            return

        tag = release.get("tag_name") if isinstance(release, dict) else None
        assets = release.get("assets") if isinstance(release, dict) else None
        names = [asset.get("name") for asset in assets if isinstance(asset, dict)] if isinstance(assets, list) else []
        if not isinstance(tag, str) or INSTALLER not in names:
            return

        version = tag.removeprefix("v")
        try:
            newer = _version_numbers(version) > _version_numbers(VERSION)
        except ValueError:
            return

        if newer:
            self.found.emit(version)

    def start(self) -> None:
        threading.Thread(target=self._run, daemon=True).start()
