
class Product:
    def __init__(self, product_id, name, price, rating, added_date):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.rating = rating
        self.added_date = added_date
        self.original_index = -1

    def __str__(self):
        return (
            f"ID: {self.product_id} | "
            f"Name: {self.name} | "
            f"Price: {self.price} | "
            f"Rating: {self.rating} | "
            f"Date: {self.added_date}"
        )
