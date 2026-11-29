# Third-party components

The repository's MIT license covers its project material. Installed libraries, native engines, OCR models, and optional external software retain the licenses and notices supplied by their maintainers. This checkout contains the application source and authored demonstration payloads. Python wheels and native engine binaries are acquired or selected during setup.

| Component | Use in FlexBraille |
| --- | --- |
| PySide6 and QtPy | Desktop interface and Qt integration. |
| NumPy and SciPy | Numerical arrays, geometry, and analysis. |
| Trimesh and Shapely | Meshes and planar geometry. |
| VTK, PyVista, and PyVistaQt | Optional-on-demand 3D views and mesh inspection. |
| PyMuPDF | PDF parsing and rendering. |
| Pillow and OpenCV | Image processing. |
| RapidOCR and ONNX Runtime | Local OCR and inference. |
| Native Liblouis and complete tables | UEB Grade 1 and Grade 2 translation. |
| FontTools | Recovery of supported source font glyphs, installed through plotting dependencies. |

`requirements.txt` records the same 14 direct Python package constraints as the application's setup. Setup additionally checks the OCR model files and native translation environment through their respective controls. A matching Python package report alone does not establish that a native library or every OCR asset works.

See each installed distribution's metadata and notices for its applicable terms. In particular, PyMuPDF offers AGPL and commercial licensing, PySide6 offers LGPL/GPL and commercial licensing, and Liblouis supplies its own library and table licenses. These dependencies have separate license terms from this repository.

[PyMuPDF licensing](https://pymupdf.io/licensing) · [Qt for Python licensing](https://doc.qt.io/qtforpython-6/licenses.html) · [Liblouis source and notices](https://github.com/liblouis/liblouis)

Optional slicer applications remain separately installed software. The authored demos demonstrate classroom workflows. Historical SAT, PSAT, AIME, and MATHCOUNTS materials used during development retain their publishers' notices and are outside the source checkout.

[Project license](../LICENSE) · [Return to the README](../README.md)
