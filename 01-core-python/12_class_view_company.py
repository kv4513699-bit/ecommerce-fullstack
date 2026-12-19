# Day 1 - Class View + Company Style Ecommerce

class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def show(self):
        return f"{self.name} - Rs.{self.price} | Stock: {self.stock}"

class Shop:
    shop_name = "Kapil Electronics"

    def __init__(self):
        self.products = []
        self.cart = []

    def add_products(self, *products):
        for p in products:
            self.products.append(p)
        print(f"{len(products)} product add ho gaye")

    def create_product(self, **details):
        p = Product(details["name"], details["price"], details["stock"])
        self.products.append(p)
        return p

    def sort_by_price(self):
        self.products.sort(key=lambda p: p.price)
        return self.products

    def apply_discount(self, percent):
        discount_fn = lambda price: int(price - (price * percent / 100))
        for p in self.products:
            p.price = discount_fn(p.price)

    def show_all(self):
        print(f"--- {Shop.shop_name} ---")
        for p in self.products:
            print(p.show())

if __name__ == "__main__":
    shop = Shop()
    shop.add_products(
        Product("Headphones", 1499, 10),
        Product("Keyboard", 999, 20)
    )
    shop.create_product(name="Mouse", price=599, stock=30)
    print("\nPehle:")
    shop.show_all()
    print("\nPrice se sort ke baad:")
    for p in shop.sort_by_price():
        print(p.show())
    print("\n10% discount ke baad:")
    shop.apply_discount(10)
    shop.show_all()
