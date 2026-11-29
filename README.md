# PDF to Braille

**FlexBraille Studio** helps sighted teachers turn PDFs, scanned worksheets, images, and text into English Braille and tactile learning materials. Teachers compare the original with an editable transcript, choose UEB Grade 1 or Grade 2, and preview the sheets students will receive.

[![Source checks](https://github.com/TekniklyStudios/PDF-to-Braille/actions/workflows/source-checks.yml/badge.svg)](https://github.com/TekniklyStudios/PDF-to-Braille/actions/workflows/source-checks.yml)
[![Python 3.11–3.13](https://img.shields.io/badge/Python-3.11%E2%80%933.13-blue)](docs/GETTING_STARTED.md)
[![License MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)

The application runs on the teacher's computer. It combines local OCR, native Liblouis translation, filled Braille tables, tactile graphics, and print preparation in one desktop workspace. Complex scanned mathematics and diagrams can require teacher corrections before final student output.

![A teacher compares an authored worksheet with its transcript and Source checks in FlexBraille.](docs/images/source-review.png)

*Illustrative interface capture from an earlier build, using an authored classroom example. [Screenshot details](docs/images/README.md).*

**Get started on Windows**

Install 64-bit CPython 3.11, 3.12, or 3.13. The recorded Windows runtime uses Python 3.13.2. Download this repository using **Code → Download ZIP**, extract it, and open PowerShell in the extracted folder, or clone it with Git.

```powershell
git clone https://github.com/TekniklyStudios/PDF-to-Braille.git
cd PDF-to-Braille
py -3.13 FlexBraille_Studio.py
```

Use `py -3.12` or `py -3.11` if that is your installed supported interpreter. First launch offers setup for the required Python packages and native translation components. Allow the setup to finish, then use **Help → Try a classroom example…** to explore an included worksheet. Initial dependency installation needs internet access. Once setup is complete, document recognition and translation run locally.

[Installation and troubleshooting](docs/GETTING_STARTED.md) · [Teacher workflow](docs/TEACHER_GUIDE.md) · [Printing and export](docs/PRINTING.md)

**What you can make**

| Material | Available tools |
| --- | --- |
| Reading passages and worksheets | PDF/image transcription, local OCR, editable text, visual reading order, headers and footers, supported bold/italic/underline, and Braille pagination. |
| Mathematics | Structured fractions, roots, mixed numbers, equations, ratios, powers, scientific notation, units, and ordered pairs. Supported source patterns can recover printed operators and scripts. |
| Tables | Editable cells with a filled Braille grid as the default, plus a selectable readable header/value format. Preserve supported headings, units, blank cells, and zeroes. |
| Graphs and geometry | Supported line, bar, scatter, pie, and geometry workflows with continuous raised paths, point markers, textures, descriptions, and Braille keys. Review availability depends on the source figure. |
| Response sheets | Supported continuous answer lines and boxes, with prompts kept with their answer areas. |
| Authored activities | Editable Cartesian graphs, number lines, function tables, measurement diagrams, and data worksheets. |

![An authored table with editable cells, filled Braille grid, and readable text previews.](docs/images/filled-table.png)

*Earlier interface capture showing blank cells and zeroes as distinct values. The teacher can choose the table or readable format.*

**Use a classroom example first**

The seven selectable classroom examples cover reading and emphasis, formula worksheets, filled tables, bar charts, columns, scan correction, and ruled answer areas. Additional examples demonstrate graph companions, reading order, spacing, and pagination. Compare the original, the current wording, and the actual student sheets before importing your own paper.

**Review, preview, then export**

1. Open **Import text, PDF or image…** or **Transcribe full document…**.
2. Compare the transcript and each flagged **Source check** with the original. Correct wording, math, table cells, and figure labels where necessary.
3. Choose the UEB grade, sheet dimensions, table format, and supported companions.
4. Inspect **Current student sheets** and run the available sheet checks.
5. Export an editable project, a transcript, text-only BRF, or the appropriate native print files.

Source comparison, sheet layout, and printer instructions each have a review status. Edits can require another check. Some unresolved source structures also hold draft BRF. Final student output stays held where required checks are pending.

**Current validation**

The public copy is **1DED034E**, derived from the recorded **D702A218** application by replacing saved local paths inside bundled examples with portable paths. The source version shown in the window is `1.16.0-candidate`. The publication manifest records the exact public-file hash and its verification results.

| Recorded check | Result and scope |
| --- | --- |
| Selected six-dot UEB tests | 3,648 / 3,648 passed on the public copy with Liblouis 3.39.0. |
| Normal desktop startup | 4 / 4 checks passed on the public copy. |
| Portable bundled examples | 11 / 11 checks passed, covering 15 demo profiles, 13 embedded source PDFs, and 12 native routes per build across both grades. |
| Historical import collection | 924 registered PDFs and 14,240 physical pages successfully imported at least once across development builds. |
| Recent AIME cases | Four tested 2018 AIME I/II pages produced 40-cell draft BRFs in both grades. Final student routes still require Source review. |
| Tactile output | Selected digital previews, nominal meshes, and export paths have targeted checks. Physical printing and tactile readability remain unverified. |

The archive count measures import coverage. Source transcription accuracy still needs checking against the original. [Validation scope and publication manifest](docs/VALIDATION.md).

**Present limits**

- OCR can omit words or alter operators, exponents, decimal points, and answer choices. Known Source checks can also miss errors.
- Complex table associations, crowded plots, rotated labels, and ambiguous geometry can require manual correction or remain available only as a teacher preview.
- Braille cells retain their physical size. Wide tables and indivisible math groups can require a larger sheet or another format.
- Text-only BRF carries Braille text. Raised grids, graphs, and answer shapes use native output.
- The single-extrusion print process is an engineering prototype. Calibrate and measure the physical result before preparing student materials.

![An authored graph example with continuous axes, textured bars, and a Braille key.](docs/images/tactile-graph.png)

*Illustrative graph workspace from an earlier build. Supported figure types have their own review and size requirements.*

**Project files and development**

`FlexBraille_Studio.py` contains the complete application source, including its setup interface and authored demos. `requirements.txt` mirrors the Python dependencies declared by the app. Native Liblouis and its complete tables are installed or selected through setup. The repository includes user guides, screenshot provenance, a publication record, and lightweight source checks.

Run the repository check without installing GUI dependencies.

```powershell
py -3.13 scripts/check_repository.py
```

For local dependency diagnostics, use the same interpreter you use to launch the app.

```powershell
py -3.13 FlexBraille_Studio.py --check-dependencies
py -3.13 FlexBraille_Studio.py --setup
```

The command-line dependency report checks Python packages and OCR model availability. Use **Tools → Dependencies / setup…** for native translation and recognition checks. [Contribution guide](CONTRIBUTING.md).

**Feedback and license**

Use the [issue templates](https://github.com/TekniklyStudios/PDF-to-Braille/issues/new/choose) to report a setup problem, a transcription or export error, or a workflow request. Include the expected result and a small shareable example where possible.

This repository uses the existing [MIT license](LICENSE). Third-party libraries and native components retain their own licenses. [Dependency notes](docs/THIRD_PARTY.md).
