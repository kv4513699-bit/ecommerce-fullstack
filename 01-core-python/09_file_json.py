import json
import os

class OrderStore:
    def __init__(self, filename):
        self.filename = filename

    def save_order(self, order):
        orders = self.load_orders()
        orders.append(order)
        with open(self.filename, "w") as f:
            json.dump(orders, f, indent=2)
        print("Order save ho gaya, total order:", len(orders))

    def load_orders(self):
        if not os.path.exists(self.filename):
            return []
        with open(self.filename, "r") as f:
            return json.load(f)

    def show_orders(self):
        for order in self.load_orders():
            print(order["id"], order["customer"], order["product"], "Rs.", order["bill"])

store = OrderStore("01-core-python/orders.json")

store.save_order({"id": 1, "customer": "Kapil", "product": "Headphones", "bill": 1499})
store.save_order({"id": 2, "customer": "Rahul", "product": "Keyboard", "bill": 1998})

print("--- Saare Order ---")
store.show_orders()
