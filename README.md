
# Multi-Criteria Product Sorting

A Python-based project that implements and compares two sorting algorithms: **Merge Sort** and **Quick Sort** to organize products using multiple sorting criteria.

## Project Overview

This project demonstrates how sorting algorithms can be applied to a real-world product management scenario.

Products are sorted based on three criteria:

1. **Price:** Ascending order (lowest price first).
2. **Rating:** Descending order (highest rating first) when prices are equal.
3. **Added Date:** Ascending order (oldest product first) when both price and rating are equal.

The project also explores algorithm stability and evaluates performance using different dataset sizes.

## Algorithms Implemented

### 1. Merge Sort
- Implemented manually using the Divide and Conquer approach.
- Stable sorting algorithm.
- Counts element moves.
- Time Complexity: O(n log n).

### 2. Quick Sort
- Implemented manually using the Lomuto Partition scheme.
- Uses the last element as the pivot.
- Not a stable sorting algorithm.
- Counts swaps.
- Average Time Complexity: O(n log n).
- Worst-case Time Complexity: O(n²).

## Project Features

- Multi-criteria product sorting.
- Manual implementation of Merge Sort and Quick Sort.
- Stability testing.
- Performance benchmarking.
- Execution time measurement.
- Comparison counting.
- Element moves and swaps counting.
- Data visualization using Matplotlib.
- Graphical User Interface (GUI) using Tkinter.
- Add and delete products through the GUI.

## Technologies Used

- Python
- Tkinter
- Matplotlib
- Random
- Time
- Datetime

## Project Structure

```text
MultiCriteriaProductSorting/
│
├── main.py
├── product.py
├── comparator.py
├── merge_sort.py
├── quick_sort.py
├── stability_test.py
├── benchmark.py
├── visualization.py
├── gui.py
├── README.md
└── .gitignore
```

## Installation and Setup

### Requirements

- Python 3.x
- Matplotlib

### Install Dependencies

```bash
pip install matplotlib
```

## How to Run

### Run the Main Program

```bash
python main.py
```

### Run Stability Test

```bash
python stability_test.py
```

### Run Performance Benchmark

```bash
python benchmark.py
```

### Run Data Visualization

```bash
python visualization.py
```

### Launch the Graphical User Interface

```bash
python gui.py
```

## Performance Benchmark

The algorithms were tested using four different dataset sizes.

| Products | Algorithm | Execution Time (ms) | Comparisons | Moves / Swaps |
|---:|---|---:|---:|---:|
| 100 | Merge Sort | 0.2142 | 543 | 672 |
| 100 | Quick Sort | 0.1686 | 691 | 280 |
| 1,000 | Merge Sort | 3.2374 | 8,714 | 9,976 |
| 1,000 | Quick Sort | 2.7171 | 11,762 | 4,340 |
| 5,000 | Merge Sort | 19.4710 | 55,205 | 61,808 |
| 5,000 | Quick Sort | 17.6281 | 70,136 | 34,970 |
| 10,000 | Merge Sort | 43.0063 | 120,473 | 133,616 |
| 10,000 | Quick Sort | 40.7475 | 174,113 | 63,894 |

*Note: Execution times may vary depending on the hardware and execution environment.*

## Stability Test Results

The stability test demonstrated that:

- **Merge Sort:** Stable (`True`)
- **Quick Sort:** Not Stable (`False`)

Merge Sort preserves the original relative order of products with identical sorting criteria, while Quick Sort does not guarantee this behavior.

## Conclusion

This project provides a practical comparison between Merge Sort and Quick Sort using a multi-criteria product sorting scenario.

The results demonstrate the differences between the two algorithms in terms of execution time, comparisons, element operations, and stability.

It also combines algorithm implementation with benchmarking, visualization, and a graphical user interface.

---

**Developed as an academic project for the Algorithms course.**
