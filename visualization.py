
import matplotlib.pyplot as plt


# Benchmark results
dataset_sizes = [100, 1000, 5000, 10000]

merge_times = [0.2396, 3.4415, 22.3022, 44.1420]
quick_times = [0.1996, 2.9570, 21.0533, 46.1761]


# Create chart
plt.figure(figsize=(10, 6))

plt.plot(
    dataset_sizes,
    merge_times,
    marker='o',
    label='Merge Sort'
)

plt.plot(
    dataset_sizes,
    quick_times,
    marker='s',
    label='Quick Sort'
)

plt.title('Execution Time Comparison')
plt.xlabel('Number of Products')
plt.ylabel('Execution Time (ms)')

plt.legend()
plt.grid(True)

plt.tight_layout()

plt.show()

# Comparisons Comparison

merge_comparisons = [543, 8714, 55205, 120473]
quick_comparisons = [691, 11762, 70136, 174113]

plt.figure(figsize=(10, 6))

plt.plot(
    dataset_sizes,
    merge_comparisons,
    marker='o',
    label='Merge Sort'
)

plt.plot(
    dataset_sizes,
    quick_comparisons,
    marker='s',
    label='Quick Sort'
)

plt.title('Comparisons Count Comparison')
plt.xlabel('Number of Products')
plt.ylabel('Number of Comparisons')

plt.legend()
plt.grid(True)

plt.tight_layout()

plt.show()

# Moves / Swaps Comparison

merge_moves = [672, 9976, 61808, 133616]
quick_swaps = [280, 4340, 34970, 63894]

plt.figure(figsize=(10, 6))

plt.plot(
    dataset_sizes,
    merge_moves,
    marker='o',
    label='Merge Sort - Element Moves'
)

plt.plot(
    dataset_sizes,
    quick_swaps,
    marker='s',
    label='Quick Sort - Swaps'
)

plt.title('Element Moves and Swaps Comparison')
plt.xlabel('Number of Products')
plt.ylabel('Number of Operations')

plt.legend()
plt.grid(True)

plt.tight_layout()

plt.show()
