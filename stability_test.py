
from product import Product
from merge_sort import merge_sort
from quick_sort import quick_sort


# Three products with equal sorting criteria
products = [
    Product(201, "Product A", 10, 4.5, "2026-01-01"),
    Product(202, "Product B", 10, 4.5, "2026-01-01"),
    Product(203, "Product C", 5, 4.0, "2026-01-01"),
]

for index, product in enumerate(products):
    product.original_index = index


print("\n===== STABILITY TEST =====")

print("\nOriginal Order:")
for product in products:
    print(product.name)


# Merge Sort
merge_result = merge_sort(products)

print("\nMerge Sort Result:")
for product in merge_result:
    print(product.name)


# Quick Sort
quick_result = quick_sort(products)

print("\nQuick Sort Result:")
for product in quick_result:
    print(product.name)


# Check stability
def check_stability(sorted_products):

    for i in range(len(sorted_products)):
        for j in range(i + 1, len(sorted_products)):

            p1 = sorted_products[i]
            p2 = sorted_products[j]

            if (
                p1.price == p2.price
                and p1.rating == p2.rating
                and p1.added_date == p2.added_date
                and p1.original_index > p2.original_index
            ):
                return False

    return True


print("\n===== STABILITY RESULTS =====")

print("Merge Sort Stable:", check_stability(merge_result))
print("Quick Sort Stable:", check_stability(quick_result))
