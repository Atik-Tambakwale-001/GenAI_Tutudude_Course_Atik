# Python NumPy Tasks

A collection of Python practice scripts covering core **NumPy** concepts—from array creation and element-wise arithmetic to aggregations, statistics, percentiles, and a mini sales analysis use case.

## Prerequisites

- Python 3.x
- [NumPy](https://numpy.org/)

Install NumPy if it is not already installed:

```bash
pip install numpy
```

## Project Structure

```text
Python_Numpy/
├── GenAI-Task1-AtikTambakwale/
│   └── creating_numpy_array.py
├── GenAI-Task2-AtikTambakwale/
│   └── important_mathematical_operations.py
├── GenAI-Task3-AtikTambakwale/
│   └── important_numpy_mathematical_formula.py
├── GenAI-Task4-AtikTambakwale/
│   └── aggregation_operations.py
├── GenAI-Task5-AtikTambakwale/
│   └── statistical_operations.py
├── GenAI-Task6-AtikTambakwale/
│   └── percentiles_and_sorting.py
└── GenAI-Task7-AtikTambakwale/
    └── mini_use_case_sales_analysis.py
```

## Task Overview

| Task | Script | Key NumPy Functions / Attributes | Description |
| :--- | :--- | :--- | :--- |
| **Task 1** | [`creating_numpy_array.py`](GenAI-Task1-AtikTambakwale/creating_numpy_array.py) | `np.arange()`, `reshape()`, `np.array()`, `.shape`, `.dtype` | Creates 1D and 2D (3x3) arrays and inspects their shapes and data types. |
| **Task 2** | [`important_mathematical_operations.py`](GenAI-Task2-AtikTambakwale/important_mathematical_operations.py) | `np.array()`, `+`, `-`, `*`, `/`, `**` | Performs element-wise addition, subtraction, multiplication, division, and squaring on two arrays. |
| **Task 3** | [`important_numpy_mathematical_formula.py`](GenAI-Task3-AtikTambakwale/important_numpy_mathematical_formula.py) | `np.sqrt()`, `np.exp()`, `np.log()`, `np.sum()`, `np.cumsum()` | Applies mathematical formulas (square root, exponential, natural log, sum, and cumulative sum) to an array. |
| **Task 4** | [`aggregation_operations.py`](GenAI-Task4-AtikTambakwale/aggregation_operations.py) | `np.sum(..., axis=0/1)`, `np.min()`, `np.max()`, `np.mean()` | Computes row-wise sums, column-wise sums, minimum, maximum, and overall mean on a 3x3 2D array. |
| **Task 5** | [`statistical_operations.py`](GenAI-Task5-AtikTambakwale/statistical_operations.py) | `np.mean()`, `np.median()`, `np.var()`, `np.min()`, `np.max()`, `np.arange()` | Calculates mean, median, variance, min, max, and a range array from `max - min` for student marks. |
| **Task 6** | [`percentiles_and_sorting.py`](GenAI-Task6-AtikTambakwale/percentiles_and_sorting.py) | `np.sort()`, `np.percentile()`, `np.mean()`, `np.sum()` | Sorts student marks, computes the 25th, 50th, and 75th percentiles, and counts scores above the mean. |
| **Task 7** | [`mini_use_case_sales_analysis.py`](GenAI-Task7-AtikTambakwale/mini_use_case_sales_analysis.py) | `np.sum()`, `np.mean()`, `np.argmax()`, `np.argmin()`, `np.std()`, `np.where()` | Analyzes 7-day sales data for total sales, daily average, peak/lowest days, standard deviation, and above-average days. |

## Detailed Breakdown

### 1. Creating NumPy Arrays
- **File:** [`GenAI-Task1-AtikTambakwale/creating_numpy_array.py`](GenAI-Task1-AtikTambakwale/creating_numpy_array.py)
- Creates a 1D array from `1` to `10` with `np.arange(1, 11)`.
- Creates a 3x3 2D array from `1` to `9` using `np.arange(1, 10).reshape(3, 3)`.
- Creates a 1D array `[10, 20, 30, 40, 50]` using `np.array()`.
- Displays each array along with its `.shape` and `.dtype`.

### 2. Important Mathematical Operations
- **File:** [`GenAI-Task2-AtikTambakwale/important_mathematical_operations.py`](GenAI-Task2-AtikTambakwale/important_mathematical_operations.py)
- Defines `A_arr = [10, 20, 30, 40]` and `B_arr = [1, 2, 3, 4]`.
- Demonstrates vectorized addition (`+`), subtraction (`-`), multiplication (`*`), division (`/`), and squaring (`A_arr ** 2`).

### 3. Important NumPy Mathematical Formulas
- **File:** [`GenAI-Task3-AtikTambakwale/important_numpy_mathematical_formula.py`](GenAI-Task3-AtikTambakwale/important_numpy_mathematical_formula.py)
- Uses `values = [2, 4, 6, 8, 10]`.
- Computes element-wise square roots (`np.sqrt`), exponentials (`np.exp`), natural logarithms (`np.log`), total sum (`np.sum`), and cumulative sum (`np.cumsum`).

### 4. Aggregation Operations
- **File:** [`GenAI-Task4-AtikTambakwale/aggregation_operations.py`](GenAI-Task4-AtikTambakwale/aggregation_operations.py)
- Uses a 3x3 matrix (`[[10, 20, 30], [40, 50, 60], [70, 80, 90]]`).
- Computes row-wise sums (`axis=1`), column-wise sums (`axis=0`), minimum, maximum, and overall mean.

### 5. Statistical Operations
- **File:** [`GenAI-Task5-AtikTambakwale/statistical_operations.py`](GenAI-Task5-AtikTambakwale/statistical_operations.py)
- Analyzes `marks = [78, 85, 90, 66, 72, 88, 95, 60]`.
- Outputs the mean, median, variance, minimum, maximum, and `np.arange(maximum_val - minimum_val)`.

### 6. Percentiles and Sorting
- **File:** [`GenAI-Task6-AtikTambakwale/percentiles_and_sorting.py`](GenAI-Task6-AtikTambakwale/percentiles_and_sorting.py)
- Sorts `marks = [78, 85, 90, 66, 72, 88, 95, 60]` with `np.sort()`.
- Computes the 25th, 50th, and 75th percentiles via `np.percentile()`.
- Counts how many marks are strictly greater than the mean (`sorted_marks > mean_val`).

### 7. Mini Use Case: Sales Analysis
- **File:** [`GenAI-Task7-AtikTambakwale/mini_use_case_sales_analysis.py`](GenAI-Task7-AtikTambakwale/mini_use_case_sales_analysis.py)
- Uses a 7-day sales array `[1200, 1500, 900, 2000, 1800, 1700, 1600]`.
- Reports total weekly sales, average daily sales, 1-based highest and lowest sales days (`argmax` / `argmin`), population standard deviation (`np.std`), and the days/values exceeding the daily average (`np.where`).

## How to Run

Run any script from the `Python_Numpy` root directory:

```bash
python GenAI-Task1-AtikTambakwale/creating_numpy_array.py
python GenAI-Task2-AtikTambakwale/important_mathematical_operations.py
python GenAI-Task3-AtikTambakwale/important_numpy_mathematical_formula.py
python GenAI-Task4-AtikTambakwale/aggregation_operations.py
python GenAI-Task5-AtikTambakwale/statistical_operations.py
python GenAI-Task6-AtikTambakwale/percentiles_and_sorting.py
python GenAI-Task7-AtikTambakwale/mini_use_case_sales_analysis.py
```
