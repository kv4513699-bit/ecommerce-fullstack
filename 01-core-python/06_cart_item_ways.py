class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

headphones = Product("Headphones", 1499)

# Tareeka 1: Dictionary
item1 = {"product": headphones, "qty": 2}
print("1 Dictionary:", item1["product"].name, item1["qty"])

# Tareeka 2: Tuple
item2 = (headphones, 2)
print("2 Tuple:", item2[0].name, item2[1])

# Tareeka 3: Alag Class
class CartItem:
    def __init__(self, product, qty):
        self.product = product
        self.qty = qty

    def subtotal(self):
        return self.product.price * self.qty

item3 = CartItem(headphones, 2)
print("3 Class:", item3.product.name, item3.qty, "Subtotal:", item3.subtotal())

# Tareeka 4: Dataclass
from dataclasses import dataclass

@dataclass
class CartItem2:
    product: Product
    qty: int

    def subtotal(self):
        return self.product.price * self.qty

item4 = CartItem2(headphones, 2)
print("4 Dataclass:", item4.product.name, item4.qty, "Subtotal:", item4.subtotal())
