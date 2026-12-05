
comparison_count = 0


def reset_comparisons():
    global comparison_count
    comparison_count = 0


def get_comparisons():
    return comparison_count


def compare_products(p1, p2):

    global comparison_count
    comparison_count += 1

    # Price: Ascending
    if p1.price < p2.price:
        return -1
    if p1.price > p2.price:
        return 1

    # Rating: Descending
    if p1.rating > p2.rating:
        return -1
    if p1.rating < p2.rating:
        return 1

    # Added Date: Ascending
    if p1.added_date < p2.added_date:
        return -1
    if p1.added_date > p2.added_date:
        return 1

    return 0
