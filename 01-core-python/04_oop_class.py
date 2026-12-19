class Product:
    def __init__(self, id, name, price, stock):
        self.id = id
        self.name = name
        self.price = price
        self.stock = stock

    def show(self):
        status = "Available" if self.stock > 0 else "Out of Stock"
        print(self.id, self.name, "Rs.", self.price, "-", status)

class CartItem:
    def __init__(self, product, qty):
        self.product = product
        self.qty = qty

    def subtotal(self):
        return self.product.price * self.qty

    def show(self):
        print(self.product.name, "x", self.qty, "=", self.subtotal())

class Cart:
    def __init__(self):
        self.items = []

    def add(self, product, qty=1):
        if product.stock < qty:
            print(product.name, "stock me nahi hai")
            return
        self.items.append(CartItem(product, qty))
        print(product.name, "x", qty, "cart me dala")

    def total(self):
        bill = 0
        for item in self.items:
            bill += item.subtotal()
        return bill

    def bill(self):
        print("--- Bill ---")
        for item in self.items:
            item.show()
        total = self.total()
        delivery = 0 if total >= 999 else 49
        print("Cart Total:", total)
        print("Delivery:", delivery)
        print("Final Bill:", total + delivery)

headphones = Product(1, "Headphones", 1499, 10)
mouse = Product(2, "Mouse", 599, 0)
keyboard = Product(3, "Keyboard", 999, 5)

for p in [headphones, mouse, keyboard]:
    p.show()

print("--- Cart ---")
cart = Cart()
cart.add(headphones, 1)
cart.add(mouse, 1)
cart.add(keyboard, 2)
cart.bill()
