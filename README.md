# HR Automation

This repository contains scripts and resources for HR attendance automation.

## Structure

- `Scripts/`: Python scripts for attendance processing and reporting.
- `Attendance PDFs/`: Source PDF files.
- `Attendance Workbook/`: Workbook outputs.
- `Logs/`: Process logs.
- `Output/`: Generated output files.

## Getting Started

1. Create and activate a virtual environment in the repository root.

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies.

   ```bash
   pip install -r requirements.txt
   ```

3. Run the app from the repository root.

   ```bash
   ./run.sh
   ```

   Or, if you prefer to activate the environment first:

   ```bash
   source .venv/bin/activate
   python Scripts/main.py
   ```

### macOS Tcl/Tk troubleshooting

If the app fails while starting the GUI with a Tcl/Tk error, install a compatible Tk and recreate the virtual environment:

```bash
brew install tcl-tk
rm -rf .venv
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```


