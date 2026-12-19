class BillCalculator:
    def __init__(self, cart):
        self.cart = cart

    def calculate_total(self):
        total = 0
        for item in self.cart:
            total += item["price"] * item["qty"]
        return total

    def delivery_charge(self):
        total = self.calculate_total()
        return 0 if total >= 999 else 49

    def print_bill(self):
        total = self.calculate_total()
        delivery = self.delivery_charge()
        print("Cart Total:", total)
        print("Delivery:", delivery)
        print("Final Bill:", total + delivery)

cart = [
    {"name": "Headphones", "price": 1499, "qty": 1},
    {"name": "Mouse", "price": 599, "qty": 2},
]

bill = BillCalculator(cart)
bill.print_bill()
