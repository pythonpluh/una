# // stdlib
from pathlib import Path
import subprocess
import runpy
import sys

# // constants
VENV = Path(__file__).resolve().parent / ".venv"
VENV_PYTHON = VENV / "Scripts" / "pythonw.exe"

# // api
if VENV_PYTHON.exists() and Path(sys.prefix).resolve() != VENV.resolve():
    subprocess.Popen([VENV_PYTHON, __file__])
else:
    runpy.run_module("una", run_name="__main__")
