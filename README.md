# One dataset, four charts

**Which category is largest?** A bar chart makes the answer easy to spot. Now ask what fraction of the total it represents. Would you still choose the same chart?

[**Open the notebook**](simple-data-visualization.ipynb) · [Try the interactive charts](https://mfarouk2012-cell.github.io/#charts) · [View the full-size figure](assets/four-charts.png)

![Four views of six values. Category 4 is largest at 50, accounting for 27.8% of the total of 180.](assets/four-charts.png)

## Reading the comparison

The six values are illustrative. Each chart keeps the same order, and gold marks the largest value.

| Question | Chart | What the original data show |
|---|---|---|
| Which category leads? | Bar | C4 reaches 50, ten units above C2. |
| Where is the largest drop? | Line | The value falls by 32 from C4 to C5. |
| Does order matter? | Scatter | Reversing the six values reverses the slope of the fitted line. |
| How much does C4 contribute? | Pie | 50 out of 180, or about 27.8%. |

C1 through C6 are category labels. Connect them with a line only when their order has meaning. The scatter plot uses positions 1 through 6 to illustrate why the choice of order matters.

## Try changing one number

Open the [notebook](simple-data-visualization.ipynb) and find the first code cell.

```python
values = [25, 40, 35, 50, 18, 12]
```

Change the last value to `52` and run all cells. The total becomes **220**, and the gold highlight moves to **C6**. Try `50` instead and see how the charts handle a tie.

## Run locally

Use Python 3.12 or 3.13. From the repository folder, run these commands in a virtual environment.

```sh
python -m pip install -r requirements.txt jupyterlab
python -m jupyterlab simple-data-visualization.ipynb
```

Choose **Run → Run All Cells**. The notebook uses NumPy and Matplotlib. All six values are in the first code cell, so no data download or API key is needed.

To check the calculations and figures without launching Jupyter, run `python -m unittest discover -s tests -v`.

---

[**Mohamed Farouk**](https://github.com/mfarouk2012-cell) · [Author website](https://mfarouk2012-cell.github.io/) · [Python code library](https://mfarouk2012-cell.github.io/#library)
