
import random
import time
from datetime import datetime, timedelta

from product import Product
from merge_sort import merge_sort
import merge_sort as merge_module

from quick_sort import quick_sort
import quick_sort as quick_module

import comparator


def generate_products(size):

    products = []
    base_date = datetime(2026, 1, 1)

    for i in range(size):

        price = random.randint(5, 5000)
        rating = round(random.uniform(1, 5), 1)

        added_date = (
            base_date + timedelta(days=random.randint(0, 364))
        ).strftime("%Y-%m-%d")

        products.append(
            Product(
                i + 1,
                f"Product {i + 1}",
                price,
                rating,
                added_date
            )
        )

    return products


def measure_performance(sort_function, products, algorithm, repeats=5):

    execution_times = []
    comparison_counts = []
    operation_counts = []

    for _ in range(repeats):

        comparator.reset_comparisons()

        if algorithm == "Merge Sort":
            merge_module.reset_moves()
        else:
            quick_module.reset_swaps()

        start_time = time.perf_counter()

        sort_function(products)

        end_time = time.perf_counter()

        execution_times.append(end_time - start_time)

        comparison_counts.append(comparator.get_comparisons())

        if algorithm == "Merge Sort":
            operation_counts.append(merge_module.get_moves())
        else:
            operation_counts.append(quick_module.get_swaps())

    average_time = sum(execution_times) / repeats
    average_comparisons = sum(comparison_counts) / repeats
    average_operations = sum(operation_counts) / repeats

    return average_time, average_comparisons, average_operations


def run_benchmark():

    random.seed(42)

    dataset_sizes = [100, 1000, 5000, 10000]

    print("\n========== PERFORMANCE BENCHMARK ==========")

    print(
        f"{'Products':<12}"
        f"{'Algorithm':<14}"
        f"{'Time(ms)':<14}"
        f"{'Comparisons':<14}"
        f"{'Moves/Swaps':<14}"
    )

    print("-" * 68)

    for size in dataset_sizes:

        products = generate_products(size)

        for name, algorithm in [
            ("Merge Sort", merge_sort),
            ("Quick Sort", quick_sort)
        ]:

            avg_time, avg_comparisons, avg_operations = measure_performance(
                algorithm, products, name
            )

            print(
                f"{size:<12}"
                f"{name:<14}"
                f"{avg_time * 1000:<14.4f}"
                f"{avg_comparisons:<14.0f}"
                f"{avg_operations:<14.0f}"
            )

    print("\n========== BENCHMARK FINISHED ==========")


if __name__ == "__main__":
    run_benchmark()
