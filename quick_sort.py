
from comparator import compare_products


swap_count = 0


def reset_swaps():
    global swap_count
    swap_count = 0


def get_swaps():
    return swap_count


def swap(arr, i, j):

    global swap_count

    if i != j:
        arr[i], arr[j] = arr[j], arr[i]
        swap_count += 1


def quick_sort(products):

    arr = products.copy()

    _quick_sort(arr, 0, len(arr) - 1)

    return arr


def _quick_sort(arr, low, high):

    if low < high:

        pivot_index = partition(arr, low, high)

        _quick_sort(arr, low, pivot_index - 1)
        _quick_sort(arr, pivot_index + 1, high)


def partition(arr, low, high):

    pivot = arr[high]

    i = low - 1

    for j in range(low, high):

        if compare_products(arr[j], pivot) <= 0:

            i += 1

            swap(arr, i, j)

    swap(arr, i + 1, high)

    return i + 1
