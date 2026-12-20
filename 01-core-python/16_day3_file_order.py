import json
import os

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Cart:
    def __init__(self):
        self.items = []

    def add(self, product, qty=1):
        self.items.append({"name": product.name, "price": product.price, "qty": qty})
        print(product.name, "cart me dala")

    def total(self):
        return sum(i["price"] * i["qty"] for i in self.items)

    def save_order(self, filename="order.json"):
        try:
            order = {"items": self.items, "total": self.total()}
            with open(filename, "w") as f:
                json.dump(order, f, indent=2)
            print(f"Order save ho gaya -> {filename}, Total: {order['total']}")
        except Exception as e:
            print("Order save nahi hua:", e)

    def load_order(self, filename="order.json"):
        try:
            with open(filename, "r") as f:
                data = json.load(f)
            print("Puraana order mil gaya:", data)
            return data
        except FileNotFoundError:
            print("Koi puraana order nahi mila, naya order banao")
            return None
        except Exception as e:
            print("File padhne me dikkat:", e)
            return None

# Chala ke dekh
cart = Cart()
cart.add(Product("Headphones", 1499))
cart.add(Product("Mouse", 599), 2)
print("Total:", cart.total())
cart.save_order()
cart.load_order()
