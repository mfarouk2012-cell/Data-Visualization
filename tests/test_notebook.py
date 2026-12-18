"""Execute the teaching notebook without a Jupyter server or a display."""

import base64
import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_hex


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "simple-data-visualization.ipynb"
CELLS = json.loads(NOTEBOOK.read_text(encoding="utf-8"))["cells"]


def run_cells(values=None):
    """Run in order, with fresh globals and an optional change to the input."""
    namespace = {}
    text = io.StringIO()
    figures = []

    def capture():
        fig = plt.gcf()
        fig.canvas.draw()
        figures.append(fig)
        plt.close(fig)

    with patch.object(plt, "show", capture), redirect_stdout(text):
        for cell in CELLS:
            if cell["cell_type"] != "code":
                continue
            source = "".join(cell["source"])
            exec(compile(source, cell["id"], "exec"), namespace)
            if cell["id"] == "inputs" and values is not None:
                namespace["values"] = values
    return namespace, figures, text.getvalue()


class NotebookTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.example, cls.figures, cls.summary = run_cells()

    def test_original_summary(self):
        self.assertIn("180 across 6 categories", self.summary)
        self.assertIn("50 in C4", self.summary)
        self.assertIn("12 in C6", self.summary)
        self.assertIn("Mean      30", self.summary)
        self.assertIn("Median    30", self.summary)
        self.assertIn("none (all values are distinct)", self.summary)

    def test_all_views_use_the_same_numbers(self):
        self.assertEqual([len(f.axes) for f in self.figures], [1, 1, 1, 1, 4])
        data = np.array([25, 40, 35, 50, 18, 12])
        for axes in ([f.axes[0] for f in self.figures[:4]], self.figures[-1].axes):
            bars, line, scatter, pie = axes
            np.testing.assert_allclose([b.get_height() for b in bars.patches], data)
            np.testing.assert_allclose(line.lines[0].get_ydata(), data)
            np.testing.assert_allclose(scatter.collections[0].get_offsets()[:, 1], data)
            shares = [(w.theta2 - w.theta1) / 360 for w in pie.patches]
            np.testing.assert_allclose(shares, data / data.sum(), atol=1e-6)
            self.assertIn("27.8%", [label.get_text() for label in pie.texts])

    def test_saved_outputs_and_preview(self):
        images = [out["data"]["image/png"] for cell in CELLS
                  for out in cell.get("outputs", []) if "image/png" in out.get("data", {})]
        self.assertEqual(len(images), 5)
        self.assertEqual(base64.b64decode(images[-1]),
                         (ROOT / "assets/four-charts.png").read_bytes())

    def test_highlight_moves(self):
        case, figures, result = run_cells([25, 40, 35, 50, 18, 52])
        self.assertIn("220 across 6 categories", result)
        self.assertIn("52 in C6", result)
        for axis in (figures[-1].axes[0], figures[-1].axes[3]):
            highlighted = [i for i, part in enumerate(axis.patches)
                           if to_hex(part.get_facecolor()) == case["GOLD"].lower()]
            self.assertEqual(highlighted, [5])

    def test_tied_maxima(self):
        case, _, result = run_cells([25, 40, 35, 50, 18, 50])
        self.assertIn("50 in C4, C6", result)
        self.assertEqual(case["colors"].count(case["GOLD"]), 2)
        self.assertEqual(case["mode_label"](case["data"]), "50")

    def test_multiple_modes(self):
        self.assertEqual(self.example["mode_label"]([1, 2, 2, 1, 3, 4]), "1, 2")

    def test_reversing_the_order(self):
        data = self.example["data"]
        x = self.example["position"]
        slope = np.polyfit(x, data, 1)[0]
        self.assertLess(slope, 0)
        self.assertAlmostEqual(np.polyfit(x, data[::-1], 1)[0], -slope)

    def test_invalid_inputs(self):
        invalid = [[], [1, 2], [[1, 2, 3], [4, 5, 6]], [0] * 6]
        invalid.extend([1, 2, 3, 4, 5, bad] for bad in (-1, np.inf, np.nan))
        for case in invalid:
            with self.subTest(case=case), self.assertRaises(ValueError):
                self.example["prepare"](case)


if __name__ == "__main__":
    unittest.main()
