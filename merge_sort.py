
from comparator import compare_products


move_count = 0


def reset_moves():
    global move_count
    move_count = 0


def get_moves():
    return move_count


def merge_sort(products):

    if len(products) <= 1:
        return products

    middle = len(products) // 2

    left_half = products[:middle]
    right_half = products[middle:]

    left_half = merge_sort(left_half)
    right_half = merge_sort(right_half)

    return merge(left_half, right_half)


def merge(left, right):

    global move_count

    result = []

    i = 0
    j = 0

    while i < len(left) and j < len(right):

        comparison = compare_products(left[i], right[j])

        if comparison <= 0:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

        move_count += 1

    while i < len(left):
        result.append(left[i])
        i += 1
        move_count += 1

    while j < len(right):
        result.append(right[j])
        j += 1
        move_count += 1

    return result
