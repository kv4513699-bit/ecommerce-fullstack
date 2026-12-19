class OutOfStockError(Exception):
    pass

class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def order(self, qty):
        if qty <= 0:
            raise ValueError("Qty 0 se zyada honi chahiye")
        if qty > self.stock:
            raise OutOfStockError(self.name + " sirf " + str(self.stock) + " bache hain")
        self.stock -= qty
        print("Order ho gaya:", self.name, "x", qty, "| Bill:", self.price * qty)

headphones = Product("Headphones", 1499, 3)

orders = [2, 5, 0, 1]

for qty in orders:
    try:
        headphones.order(qty)
    except OutOfStockError as e:
        print("Stock wali galti:", e)
    except ValueError as e:
        print("Qty wali galti:", e)
    finally:
        print("--- bacha stock:", headphones.stock)
