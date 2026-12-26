"""Exercise the batch import handler without launching Qt or dependency setup."""

import ast
import csv
import re
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock


class LabelImportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        source = Path(__file__).resolve().parents[1] / "FlexBraille_Studio.py"
        tree = ast.parse(source.read_text(encoding="utf-8"))
        window = next(node for node in tree.body if isinstance(node, ast.ClassDef)
                      and node.name == "FlexBrailleWindow")
        functions = [next(node for node in body if isinstance(node, ast.FunctionDef)
                          and node.name == name) for body, name in (
            (window.body, "import_csv"), (tree.body, "fb_classroom_translation_mode_ids"))]
        cls.qt = Mock()
        namespace = dict(csv=csv, re=re, QtWidgets=cls.qt)
        exec(compile(ast.Module(body=functions, type_ignores=[]), str(source), "exec"), namespace)
        cls.import_csv = staticmethod(namespace["import_csv"])

    def load(self, contents):
        window = Mock(_busy=False)
        with TemporaryDirectory() as directory:
            path = Path(directory) / "labels.csv"
            path.write_text(contents, encoding="utf-8-sig")
            self.qt.QFileDialog.getOpenFileName.return_value = (str(path), "")
            self.import_csv(window)
        return window

    def test_invalid_record_preserves_batch(self):
        for contents in (
            'id,text\nA,Water\nB,Salt, dissolved\n',
            'id,text\nA\n',
            'id,text,text\nA,Water,Ice\n',
            'id,text\nA,"Water\nB,Ice\n',
        ):
            with self.subTest(contents=contents):
                window = self.load(contents)
                window.labels.setRowCount.assert_not_called()
                window._add_rows.assert_not_called()
                window._task_error.assert_called_once()

    def test_quoted_labels(self):
        for mode in ("UEB_G1", "UEB_G2"):
            window = self.load(f'id,text,braille_mode\nA,"Salt, dissolved\nin water",{mode}\n')
            window._task_error.assert_not_called()
            window._add_rows.assert_called_once_with([
                dict(id="A", text="Salt, dissolved\nin water", mode=mode, width=100, height=50, quantity=1)
            ])


if __name__ == "__main__":
    unittest.main()
