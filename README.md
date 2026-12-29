# Python for Data Engineering

Learn Python by doing it, from your first line of code to a working data pipeline.

These are the free notebooks for the **Python for Data Engineering** video series on [DatacoreX](https://www.youtube.com/@DatacoreX). Each part has a practice notebook with empty cells and a solutions notebook.

## How to use this repository

1. Open the practice notebook for the part you are watching.
2. Read the task, pause the video, and try it yourself.
3. Compare your answer with the solutions notebook.

New to Python? Start with Part 1 and go in order.

## Course contents

| Part | Topic | What you will practise | Practice | Answers | Extra file |
|---|---|---|---|---|---|
| 1 | Python fundamentals | Variables, data types, operators, loops, functions, comprehensions | [Notebook](Python%20Part%201%20Notebook.ipynb) | [Solutions](Python%20Part%201%20Solutions.ipynb) |  |
| 2 | Python in practice | `==` and `is`, money and decimals, text, converting values | [Notebook](Python%20Part%202%20Notebook.ipynb) | [Solutions](Python%20Part%202%20Solutions.ipynb) |  |
| 3 | Conditions and loops | `if` order, the `or` bug, `enumerate`, `break`, list comprehensions | [Notebook](Python%20Part%203%20Notebook.ipynb) | [Solutions](Python%20Part%203%20Solutions.ipynb) |  |
| 4 | Lists and dictionaries | Missing keys, sets, and filter, join and group like SQL | [Notebook](Python%20Part%204%20Notebook.ipynb) | [Solutions](Python%20Part%204%20Solutions.ipynb) |  |
| 5 | Functions | The default list trap, `*args`, generators, a tested cleaning function | [Notebook](Python%20Part%205%20Notebook.ipynb) | [Solutions](Python%20Part%205%20Solutions.ipynb) |  |
| 6 | Files, CSV and JSON | `pathlib`, CSV, JSON Lines, encoding, cleaning a messy file | [Notebook](Python%20Part%206%20Notebook.ipynb) | [Solutions](Python%20Part%206%20Solutions.ipynb) | [orders.csv](orders.csv) |
| 7 | Error handling | `try` and `except`, raising errors, logging, retries | [Notebook](Python%20Part%207%20Notebook.ipynb) | [Solutions](Python%20Part%207%20Solutions.ipynb) |  |
| 8 | Working with APIs | `requests`, API keys, timeouts, POST, pagination | [Notebook](Python%20Part%208%20Notebook.ipynb) | [Solutions](Python%20Part%208%20Solutions.ipynb) | [practice_api.py](practice_api.py) |
| 9 | Mini data pipeline | Extract, transform, load, SQLite, upserts, data quality checks | [Notebook](Python%20Part%209%20Notebook.ipynb) | [Solutions](Python%20Part%209%20Solutions.ipynb) | [daily_orders.csv](daily_orders.csv) |
| 10 | Bonus: classes and objects | `self`, `super()`, the shared list trap, `@property`, data classes | [Notebook](Python%20Part%2010%20Notebook.ipynb) | [Solutions](Python%20Part%2010%20Solutions.ipynb) |  |
| 11 | Bonus: modules and Python 3.15 | Imports, `pip`, `venv`, `frozendict`, lazy imports, a command line tool | [Notebook](Python%20Part%2011%20Notebook.ipynb) | [Solutions](Python%20Part%2011%20Solutions.ipynb) |  |

New videos come out every Tuesday and Friday, so a notebook may be here before its video.

## Run the notebooks

### On your computer

1. Click **Code**, then **Download ZIP**, and unzip it.
2. Open a terminal in that folder and run:

```bash
pip install jupyterlab requests
jupyter lab
```

### In Google Colab

1. Download the notebook you want.
2. Open [Google Colab](https://colab.research.google.com), then choose **File > Upload notebook**.
3. For Parts 6, 8 and 9, also upload the extra file from the table, using the **Files** panel on the left.

## Good to know

- **Some errors are there on purpose.** Several tasks show a common mistake first, then fix it.
- **Python version:** the code was tested on Python 3.15.3. In Part 11, tasks 11 to 13 need Python 3.15 or newer.
- **Part 8:** `practice_api.py` is a small API that runs on your own computer. You don't need to sign up or buy a key.
- **Part 11 on Windows:** use `.venv\Scripts\python` in tasks 7 and 8.

## Questions and mistakes

Found a mistake, or stuck on a task? Open an issue here, or leave a comment on the video.

If the course helps you, star this repository and [subscribe to DatacoreX](https://www.youtube.com/@DatacoreX?sub_confirmation=1).
