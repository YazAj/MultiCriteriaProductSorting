
from product import Product
from merge_sort import merge_sort
from quick_sort import quick_sort


# Create sample products
products = [
    Product(101, "Laptop", 500, 4.5, "2026-01-15"),
    Product(102, "Mouse", 10, 4.8, "2026-02-10"),
    Product(103, "Keyboard", 25, 4.2, "2026-01-20"),
    Product(104, "Monitor", 200, 4.7, "2026-02-05"),
    Product(105, "Headphones", 25, 4.9, "2026-01-10"),

    # Same price and rating, different dates
    Product(106, "Webcam", 100, 4.5, "2026-03-15"),
    Product(107, "Microphone", 100, 4.5, "2026-01-05"),
]


# Save original positions
for index, product in enumerate(products):
    product.original_index = index


# Display original products
print("\n===== ORIGINAL PRODUCTS =====")

for product in products:
    print(product)


# Run Merge Sort
sorted_products = merge_sort(products)

print("\n===== MERGE SORT RESULTS =====")

for product in sorted_products:
    print(product)


# Run Quick Sort
quick_sorted_products = quick_sort(products)

print("\n===== QUICK SORT RESULTS =====")

for product in quick_sorted_products:
    print(product)


print("\n===== PROGRAM FINISHED =====")
