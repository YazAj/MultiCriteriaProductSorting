
import tkinter as tk
from tkinter import ttk
import time
from datetime import datetime

from product import Product
from merge_sort import merge_sort
from quick_sort import quick_sort

import merge_sort as merge_module
import quick_sort as quick_module
import comparator


# =================================
# Main Window
# =================================

root = tk.Tk()
root.title("Multi-Criteria Product Sorting")
root.geometry("1050x780")
root.resizable(False, False)


# =================================
# Main Title
# =================================

title_label = ttk.Label(
    root,
    text="Multi-Criteria Product Sorting",
    font=("Arial", 22, "bold")
)
title_label.pack(pady=15)


# =================================
# Sample Products
# =================================

original_products = [
    Product(1, "Mouse", 15, 4.5, "2026-01-10"),
    Product(2, "Keyboard", 30, 4.8, "2026-01-05"),
    Product(3, "Monitor", 150, 4.7, "2026-01-15"),
    Product(4, "Headphones", 50, 4.9, "2026-01-08"),
    Product(5, "Laptop", 700, 4.6, "2026-01-20")
]


# =================================
# Products Table
# =================================

table_frame = ttk.LabelFrame(
    root,
    text="Products",
    padding=15
)
table_frame.pack(fill="both", expand=True, padx=25, pady=10)

columns = ("ID", "Name", "Price", "Rating", "Added Date")

product_table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=9
)

product_table.heading("ID", text="ID")
product_table.heading("Name", text="Product Name")
product_table.heading("Price", text="Price")
product_table.heading("Rating", text="Rating")
product_table.heading("Added Date", text="Added Date")

product_table.column("ID", width=70, anchor="center")
product_table.column("Name", width=280, anchor="center")
product_table.column("Price", width=130, anchor="center")
product_table.column("Rating", width=130, anchor="center")
product_table.column("Added Date", width=200, anchor="center")

product_table.pack(fill="both", expand=True)


# =================================
# Display Products
# =================================

def display_products(product_list):

    for item in product_table.get_children():
        product_table.delete(item)

    for product in product_list:
        product_table.insert(
            "",
            "end",
            values=(
                product.product_id,
                product.name,
                product.price,
                product.rating,
                product.added_date
            )
        )


display_products(original_products)


# =================================
# Add New Product Section
# =================================

add_frame = ttk.LabelFrame(
    root,
    text="Add New Product",
    padding=10
)
add_frame.pack(fill="x", padx=25, pady=8)


ttk.Label(add_frame, text="Name:").grid(
    row=0, column=0, padx=5, pady=5
)
name_entry = ttk.Entry(add_frame, width=18)
name_entry.grid(row=0, column=1, padx=5, pady=5)


ttk.Label(add_frame, text="Price:").grid(
    row=0, column=2, padx=5, pady=5
)
price_entry = ttk.Entry(add_frame, width=12)
price_entry.grid(row=0, column=3, padx=5, pady=5)


ttk.Label(add_frame, text="Rating:").grid(
    row=0, column=4, padx=5, pady=5
)
rating_entry = ttk.Entry(add_frame, width=10)
rating_entry.grid(row=0, column=5, padx=5, pady=5)


ttk.Label(add_frame, text="Date (YYYY-MM-DD):").grid(
    row=1, column=0, padx=5, pady=5
)
date_entry = ttk.Entry(add_frame, width=18)
date_entry.grid(row=1, column=1, padx=5, pady=5)


status_label = ttk.Label(
    add_frame,
    text="Enter product information"
)
status_label.grid(row=2, column=0, columnspan=6, pady=5)


# =================================
# Add Product Function
# =================================

def add_product():

    name = name_entry.get().strip()
    price_text = price_entry.get().strip()
    rating_text = rating_entry.get().strip()
    added_date = date_entry.get().strip()

    try:

        if not name or not price_text or not rating_text or not added_date:
            raise ValueError("All fields are required.")

        price = float(price_text)
        rating = float(rating_text)

        if price <= 0:
            raise ValueError("Price must be greater than zero.")

        if not 1 <= rating <= 5:
            raise ValueError("Rating must be between 1 and 5.")

        datetime.strptime(added_date, "%Y-%m-%d")

        new_id = max(
            (product.product_id for product in original_products),
            default=0
        ) + 1

        new_product = Product(
            new_id,
            name,
            price,
            rating,
            added_date
        )

        original_products.append(new_product)

        display_products(original_products)

        status_label.config(
            text=f"{name} added successfully!"
        )

        name_entry.delete(0, tk.END)
        price_entry.delete(0, tk.END)
        rating_entry.delete(0, tk.END)
        date_entry.delete(0, tk.END)

        print(f"\nNew product added: {new_product}")

    except ValueError as error:

        status_label.config(
            text=f"Error: {error}"
        )


add_button = ttk.Button(
    add_frame,
    text="Add Product",
    command=add_product
)
add_button.grid(row=1, column=3, padx=5, pady=5)


# =================================
# Delete Product Function
# =================================

def delete_product():

    selected_item = product_table.selection()

    if not selected_item:
        status_label.config(
            text="Please select a product to delete."
        )
        return

    selected_values = product_table.item(
        selected_item[0],
        "values"
    )

    selected_id = int(selected_values[0])

    for product in original_products:
        if product.product_id == selected_id:
            original_products.remove(product)
            break

    display_products(original_products)

    status_label.config(
        text=f"Product ID {selected_id} deleted successfully."
    )

    result_label.config(
        text="Product list updated. Run sorting again if needed."
    )

    print(f"\nProduct ID {selected_id} deleted.")


# =================================
# Sorting Function
# =================================

def sort_products(algorithm):

    input_products = original_products.copy()

    comparator.reset_comparisons()

    if algorithm == "merge":
        merge_module.reset_moves()

    elif algorithm == "quick":
        quick_module.reset_swaps()

    else:
        return

    start_time = time.perf_counter()

    if algorithm == "merge":

        sorted_products = merge_sort(input_products)
        algorithm_name = "Merge Sort"
        operations = merge_module.get_moves()
        operation_name = "Element Moves"

    else:

        sorted_products = quick_sort(input_products)
        algorithm_name = "Quick Sort"
        operations = quick_module.get_swaps()
        operation_name = "Swaps"

    end_time = time.perf_counter()

    execution_time = (end_time - start_time) * 1000
    comparisons = comparator.get_comparisons()

    display_products(sorted_products)

    result_label.config(
        text=(
            f"Algorithm: {algorithm_name}\n"
            f"Execution Time: {execution_time:.4f} ms\n"
            f"Comparisons: {comparisons}\n"
            f"{operation_name}: {operations}"
        )
    )

    print("\n================================")
    print(f"{algorithm_name} RESULTS")
    print("================================")

    print("\nSorted Order:")
    for product in sorted_products:
        print(product.name, product.price)

    print("\nPerformance Results:")
    print(f"Execution Time: {execution_time:.4f} ms")
    print(f"Comparisons: {comparisons}")
    print(f"{operation_name}: {operations}")


# =================================
# Reset Function
# =================================

def reset_order():

    display_products(original_products)

    result_label.config(
        text="Original product order restored."
    )

    status_label.config(
        text="Product list restored to its current original order."
    )

    print("\nProduct list restored.")


# =================================
# Action Buttons
# =================================

button_frame = ttk.Frame(root)
button_frame.pack(pady=12)


merge_button = ttk.Button(
    button_frame,
    text="Sort Using Merge Sort",
    command=lambda: sort_products("merge")
)
merge_button.pack(side="left", padx=8)


quick_button = ttk.Button(
    button_frame,
    text="Sort Using Quick Sort",
    command=lambda: sort_products("quick")
)
quick_button.pack(side="left", padx=8)


reset_button = ttk.Button(
    button_frame,
    text="Reset Order",
    command=reset_order
)
reset_button.pack(side="left", padx=8)


delete_button = ttk.Button(
    button_frame,
    text="Delete Selected Product",
    command=delete_product
)
delete_button.pack(side="left", padx=8)


# =================================
# Performance Results
# =================================

result_frame = ttk.LabelFrame(
    root,
    text="Performance Results",
    padding=15
)
result_frame.pack(fill="x", padx=25, pady=10)


result_label = ttk.Label(
    result_frame,
    text="Choose a sorting algorithm",
    font=("Arial", 12),
    justify="center"
)
result_label.pack(pady=10)


# =================================
# Run Application
# =================================

root.mainloop()
