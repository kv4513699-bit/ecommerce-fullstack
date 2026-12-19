class Product:
    def __init__(self, name, price):
        self.name = name
        self.__price = price

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, new_price):
        if new_price <= 0:
            print("Galat price hai, price nahi badla")
            return
        self.__price = new_price
        print(self.name, "ka naya price:", new_price)

    def apply_discount(self, percent):
        discount = self.__price * percent / 100
        self.__price = self.__price - discount
        print(percent, "% discount ke baad price:", self.__price)

headphones = Product("Headphones", 1499)
print(headphones.name, "Rs.", headphones.price)

headphones.price = 1299
headphones.price = -500
headphones.apply_discount(10)

print("Final price:", headphones.price)
