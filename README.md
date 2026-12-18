# One dataset, four charts

**[Open the Python notebook](simple-data-visualization.ipynb)** · [Mohamed Farouk](https://github.com/mfarouk2012-cell)

Which chart makes it easiest to spot the largest value? The notebook plots the same six numbers four ways, then puts the charts side by side.

| Category | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Value | 25 | 40 | 35 | 50 | 18 | 12 |

## What to look for

- **Bar chart** — Compare categories 2 and 4. Their heights differ by 10.
- **Pie chart** — The highlighted slice represents category 4, or 50 of the 180 total.
- **Line chart** — Follow the drop from 50 to 18. Connecting the points makes sense when the categories have a meaningful order.
- **Scatter plot** — The fitted line uses the positions of the categories. Try changing their order to see how the slope changes.

## Run it locally

Download the [notebook](simple-data-visualization.ipynb). In the folder where you saved it, run the following commands in a Python 3 environment.

```sh
python -m pip install jupyterlab matplotlib numpy pandas seaborn
python -m jupyterlab simple-data-visualization.ipynb
```

In JupyterLab, run the cells from top to bottom. With the original values, the mean and median are both 30.

## Try a change

In **USER CUSTOMIZATION SECTION**, change the last value from `12` to `52` and run all cells again. Which chart makes the new maximum easiest to find? The pie chart still highlights the fourth slice because its position is set by `explode`. Move the `0.1` to the last position to highlight category 6.

[Author website](https://mfarouk2012-cell.github.io/) · [More Python examples](https://mfarouk2012-cell.github.io/#library)
