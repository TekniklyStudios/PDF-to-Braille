# Getting started

FlexBraille Studio is a desktop application. The recorded runtime is Windows 11 on AMD64 with 64-bit CPython 3.13.2. The setup supports CPython 3.11, 3.12, and 3.13 on 64-bit Windows. Include Tcl/Tk and virtual-environment support in the Python installation. Some corroborating source reads use Windows OCR with installed English recognition data. Other operating systems require compatible Python packages and a native Liblouis installation and have less verification in this project.

Download and extract the repository, or clone it with Git. Open PowerShell in the directory containing `FlexBraille_Studio.py` and run it with your supported installed Python.

```powershell
py -3.13 FlexBraille_Studio.py
```

If you have Python 3.12 or 3.11, use `py -3.12` or `py -3.11`. If the Python launcher is unavailable, run the full path to your Python executable followed by `FlexBraille_Studio.py`.

First-run setup checks the required Python packages. It can create a managed environment under the user's application-data directory and install the supported dependencies there. Initial installation needs network access and sufficient disk space for Qt, VTK, and the OCR runtime. Setup uses an existing installed Python.

When the main window opens, the startup checks locate or offer installation of native Liblouis and its complete tables on Windows. Open **Tools → Dependencies / setup…** to inspect native translation and local recognition status. The built-in dot generator works without a separate slicer executable.

Choose **Help → Try a classroom example…**. Select an example, inspect its original and current words, then view its student sheets. Use the demo's reset controls to return to its starting state. Some examples deliberately include a recognition error or pending review.

You can launch setup explicitly.

```powershell
py -3.13 FlexBraille_Studio.py --setup
```

To install the managed Python dependencies without opening the main workspace, use the following command. Its output identifies the managed interpreter.

```powershell
py -3.13 FlexBraille_Studio.py --install-dependencies
```

To report Python package versions and OCR model availability, use the launch interpreter or the managed interpreter reported by setup.

```powershell
py -3.13 FlexBraille_Studio.py --check-dependencies
```

That command reports on the Python environment. The GUI dependency checks additionally exercise native Liblouis and recognition. An incomplete or different Python environment can report missing packages even when a managed environment is already installed.

For manual Python package installation, create a virtual environment and install `requirements.txt`. You must also provide native Liblouis with complete tables through setup. Modern PDF glyph recovery uses FontTools, which is installed through the plotting dependencies.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe FlexBraille_Studio.py
```

If a package import fails, open setup and review its error details. Use a supported 64-bit interpreter and let setup create its managed environment. If OCR setup reports missing models, repair the environment through setup and run its recognition check. If translation is unavailable, select the matching Liblouis library and full table directory in the dependency controls.

A size refusal identifies content that cannot fit at the selected Braille scale. Increase the sheet dimensions, choose Readable text for a wide table, or correct the content's grouping. A pending Source check requires comparison and correction against the original.

[Continue with the teacher workflow](TEACHER_GUIDE.md) · [Printing and export](PRINTING.md) · [Return to the README](../README.md)
