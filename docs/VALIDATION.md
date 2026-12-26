# Validation and build identity

The public application is derived from the recorded D702A218 development build. Its window identifies the application as `1.16.0-candidate`. `PUBLICATION.json` records the exact SHA-256 of the public Python file, the original build identity, and the scope of the publication checks.

The current source adds label CSV validation after build 1DED034E. Run `python scripts/test_label_csv.py` for the import checks. The native and publication results below describe the earlier builds.

For publication, 63 saved source-path fields in four compressed demonstration bundles were replaced with portable paths. Their bundle checksums were renewed. The authored source assets, transcript wording, saved review decisions, and other application code remain byte-identical to the recorded build. The local audit proved that reversing those eight payload/checksum edits reconstructs the original file exactly.

The public copy 1DED034E passed the same 3,648 selected forward six-dot UEB cases with native Liblouis 3.39.0 and four normal startup checks. The UEB cases come from upstream Liblouis test material with pinned tables. They exercise the translator given known input. OCR, reading order, mathematical reconstruction, figure association, and physical printing have separate verification scopes.

Publication demo checks passed 11 of 11 assertions. All 15 demo profiles materialized and rendered, with all 13 embedded source PDFs preserved. Six cases in both grades produced 12 native routes per build. Source words, cells, dots, rule paths, saved decisions, and pending Source holds agreed. The comparison accounted for the changed saved path, its derived recognition hash, and the random identifiers the application generates for table groups.

The development import catalog contains 924 registered PDF identities and 14,240 physical pages successfully imported at least once across recorded builds.

| Family | Registered PDFs | Physical pages imported across builds |
| --- | --- | --- |
| SAT | 156 | 5,588 |
| PSAT | 63 | 2,611 |
| MATHCOUNTS | 572 | 4,947 |
| AIME | 133 | 1,094 |
| Total | 924 | 14,240 |

The collection includes standalone papers, extracts, teacher editions, and other registered historical material. These counts describe the local registry and completed imports. They do not measure transcription accuracy or establish that every historical publication was obtained. The full collection has not been rerun on this publication copy.

Targeted development checks include Grade 1 and Grade 2 drafts for physical pages 2–3 of 2018 AIME I and II, a 200 × 200 mm shaded-diagram teacher preview, and the inherited MATHCOUNTS page 88 standalone coordinate-diagram STL route. The AIME pages still require Source review before final BRF and Student Sheets. MATHCOUNTS whole-worksheet routes still require their source checks. The separate diagram export has its own checked scope.

Recognition changes were also exercised on changed root operands, different diagram labels and geometry, and controls with missing source marks. Those tests support transfer for the checked patterns. They leave broader mathematical OCR and diagram interpretation open.

The source checkout provides a standard-library repository check.

```powershell
py -3.13 scripts/check_repository.py
```

It checks source syntax, direct dependency consistency, all four demo payload checksums, portable saved demo paths, public source identity, and local Markdown links. GitHub Actions runs it on Python 3.11, 3.12, and 3.13. Application changes should update the publication record with the new file identity and the checks actually performed.

Fresh publication runtime results are recorded in `PUBLICATION.json`. The large development corpus, machine-specific logs, and historical standalone receipts remain in the development workspace. The manifest carries their hashes and finite summaries where relevant.

Physical dot quality, substrate behavior, adhesion, and tactile readability have not been validated by these digital checks. Use the [printing guide](PRINTING.md) to review calibration and file formats.

[Publication manifest](../PUBLICATION.json) · [Teacher workflow](TEACHER_GUIDE.md) · [Return to the README](../README.md)
