# Contributing

Contributions should improve the teacher's path from a source document to accurate, usable student sheets. Open an issue with a concrete example of the problem or submit a focused pull request describing the resulting behavior.

For setup reports, include the operating system, Python version and architecture, application revision, dependency report, and the command or control that failed. For transcription or export problems, include the UEB grade, physical source page, import method, sheet dimensions, expected result, actual result, and relevant Source-check message.

A short original worksheet is often enough to reproduce an issue. Attach material you can share, and remove student information from public examples. If the original cannot be shared, explain its layout and provide an authored reproduction with the same problem.

The complete application is maintained in `FlexBraille_Studio.py`. Its built-in setup declares the direct dependency constraints. Keep `requirements.txt` consistent if those declarations change. Preserve the source-review state and student-output checks expected by existing callers.

Run the repository check with any supported Python.

```powershell
py -3.13 scripts/check_repository.py
```

For an application change, exercise the normal teacher entry point and check the actual resulting cells, layout, or export. For OCR or geometry recognition, use a different positive example and a near-match that should remain unresolved. Record which cases and grades were checked. Existing published counts describe their recorded build and scope.

The GitHub workflow checks source syntax, dependency declarations, publication metadata, and local documentation links. Native GUI, OCR, UEB, and physical printing require their own verification appropriate to the change.

Include the reason for a behavior change, its expected result, the checks you performed, and any remaining limitation in your pull request.

[Setup guide](docs/GETTING_STARTED.md) · [Recorded validation](docs/VALIDATION.md)
