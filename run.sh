#!/usr/bin/env bash

# Run this script from the repository root:
# ./run.sh

cd "$(dirname "$0")"

if [[ ! -d ".venv" ]]; then
  echo "Error: .venv not found. Create the virtual environment first with:"
  echo "  python3 -m venv .venv"
  echo "  source .venv/bin/activate"
  echo "  pip install -r requirements.txt"
  exit 1
fi

PYTHON="./.venv/bin/python"
if ! "$PYTHON" - <<'PY'
import tkinter
root = tkinter.Tk()
root.destroy()
PY
then
  echo "Error: Tcl/Tk is not configured correctly for this Python environment."
  echo "This project requires a working Tk installation to start the GUI."
  echo "On macOS, install a compatible Tcl/Tk and use a Python build linked against it."
  echo "Try the following steps:"
  echo "  brew install tcl-tk"
  echo "  rm -rf .venv"
  echo "  python3 -m venv .venv"
  echo "  source .venv/bin/activate"
  echo "  pip install -r requirements.txt"
  exit 1
fi

"$PYTHON" Scripts/main.py
