# Printing and export

Choose the file type for the output you need. Inspect the current student sheets and resolve the applicable source and layout checks before preparing student materials.

| Output | What it contains |
| --- | --- |
| Editable project `.fbp` | Reopenable content and design settings. |
| Transcript `.txt` or `.json` | Wording or editable document-review data. |
| Text-only `.brf` | Braille text with configured cell width and lines per page for an embosser workflow. Use Readable text for tables. |
| Nominal `.stl` or `.3mf` | A reference model of the raised geometry. Some supported checked diagrams can export a standalone model. |
| Inspected `.gcode` | The app's generated dot-deposition and supported graphic instructions for the configured printer. |
| Job ZIP | Available after successful instruction checks, with the generated program, nominal geometry, settings, and QA records. |

Raised table grids, graph paths, and response shapes require native output. Text-only BRF has no continuous artwork. Confirm that the selected BRF cell width and page length match the embosser settings you will use.

The dot process uses one stationary, metered extrusion per Braille dot with a fixed 0.8 mm nozzle. Supported exploratory graphics use moving paths for raised features. Dose, deposition gap, dwell, lift, substrate mounting, and printer configuration affect the physical result.

Open **Print setup**, choose the intended printer settings, and use the six-dot calibration coupon before a large job. Measure the resulting dots and inspect adhesion and clearance on the actual material. Nominal height and diameter in a preview describe the target geometry. The physical process and tactile readability have not been validated by the recorded digital checks.

Use Build, Generate, the reported checks, and Export in that order. Changes to content or settings can require rebuilding. A changed generated file requires rechecking before final export.

The Software & appearance controls can hand files to PrusaSlicer, ElegooSlicer, Bambu Studio, or Creality Print where the configured tools and printer support them. Opening a nominal model in a slicer and re-slicing it produces that slicer's conventional toolpaths. Retaining the application's single-extrusion dot sequence requires its generated and inspected program. Bambu Studio handoff provides a `.gcode.3mf` program package and a separate design reference where supported.

Printer setup includes travel dimensions, firmware, startup, fixtures, and the mounted substrate. The application generates files and can open external software. Sending and starting the physical job is part of the external printer workflow.

[Teacher workflow](TEACHER_GUIDE.md) · [Return to the README](../README.md)
