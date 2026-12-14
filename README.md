<p align="center">
  <img src="assets/images/una/face_axe_grin.png" width="240" alt="una">
</p>

<h1 align="center">una</h1>

<p align="center">una aka yandere from dogma wow</p>

<p align="center">
  <a href="https://github.com/pythonpluh/una/releases/latest/download/Una-Setup.exe">windows</a> ·
  <a href="https://github.com/pythonpluh/una/releases/latest/download/Una.dmg">mac</a> ·
  <a href="https://github.com/pythonpluh/una/releases/latest/download/Una.rpm">fedora</a>
</p>

## install

grab it from [releases](https://github.com/pythonpluh/una/releases)

its not signed (im NOT paying 200 dollars) so windows and mac are going to be whining about it

on windows hit more info then run anyway

on mac go to system settings > privacy & security n hit open anyway (mac needs apple silicon + macos 14 or newer btw)

fedora is jus `sudo dnf install ./Una.rpm`. on gnome u gotta log out n back in once for her tray icon to show

## beyond the game

fan content thats off by default. you have to enable it in her settings for her to get some features the game didn't have before...like watching what ur doing, using ur pc, or shutting it down when u die. anything you have unsaved is lost if she does it.

## from source

u need python 3.12 or newer

    python -m venv .venv
    .venv/bin/pip install -r requirements.txt
    .venv/bin/python -m una

on windows its `.venv\Scripts\` instead of `.venv/bin/`

## build

    .venv/bin/pip install -r requirements-dev.txt
    .venv/bin/python tools/build.py

## license

MIT, see [LICENSE](LICENSE)
