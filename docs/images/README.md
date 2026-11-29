# Interface screenshots

These historical screenshots illustrate FlexBraille's teacher workflow using authored examples. They were captured on the builds identified below, which precede the published D702A218 application. Labels and layout may differ in later builds.

The PNG files are byte-for-byte copies of the original captures. Visual inspection found no visible personal paths or examination text. The garden worksheet, small table, and graph are authored demonstration material. Source review status and draft labels shown in the images reflect the captured session.

Original paths below are relative to the local development workspace. The original evidence records remain in that workspace.

## Source review

[source-review.png](source-review.png) shows an authored garden worksheet beside its transcript and pending Source checks.

- Original capture `work/ux_review/screenshots/04_source_checks.png`
- Capture lineage `work/ux_review/UI_INSPECTION.json` and `work/ux_review/snapshot_ui.py`
- Application SHA-256 `4c26a3d7ea017039fcb6a7907ee00ae16c2b90ecd618efd7bf56331e3ba648cc`
- Image SHA-256 `0920636d1313028de044a55f5bec2efa61c15fb2efece6959133ac4ecb13bd24`
- The capture loaded the saved authored `R17_C_garden_patch_areas` example and used isolated preferences. Its inspection record reports that recognition was not executed during capture.

## Filled table and readable text

[filled-table.png](filled-table.png) shows the editable Group/Fruit/Milk example with filled Braille grid and readable header/value previews. Printed zero and empty cells remain distinct.

- Original capture `output/pdf/UX_04_Table_Choice_Previews/evidence/captures_final/01_blank_zero.png`
- Capture lineage `output/pdf/UX_04_Table_Choice_Previews/evidence/captures_final/CAPTURE.json`, `output/pdf/UX_04_Table_Choice_Previews/MANIFEST.json`, and `output/pdf/UX_04_Table_Choice_Previews/evidence/reproduction/capture_table_ui.py`
- Application SHA-256 `5283a79a466f117180cab3d2d7cdc6466a700da4922427913da3c9666d959c18`
- Image SHA-256 `c7315367c56d8419c35384924020dcecf055afad4103d0f6fe75824511b868c6`
- The capture records the authored matrix with North, South, and West rows. The displayed previews are drafts, and Source review remains a separate step.

## Authored tactile graph

[tactile-graph.png](tactile-graph.png) shows the built-in Bars demonstration with continuous axes and editable textured bars.

- Original capture `work/ux_review/screenshots/05_existing_graph_example.png`
- Capture lineage `work/ux_review/UI_INSPECTION.json` and `work/ux_review/snapshot_ui.py`
- Application SHA-256 `4c26a3d7ea017039fcb6a7907ee00ae16c2b90ecd618efd7bf56331e3ba648cc`
- Image SHA-256 `dc1cdd92a9babf48534ee475bb35800839d3472cd98d03157841ce587137493e`
- The capture script opened the graph dialog and loaded its built-in `bars` example. The graph remains in Draft review in the screenshot. The image illustrates nominal geometry and editing controls.
