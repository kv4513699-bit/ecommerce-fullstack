class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def show(self):
        print(self.name, "Rs.", self.price)

class ElectronicsProduct(Product):
    def __init__(self, name, price, warranty_years):
        super().__init__(name, price)
        self.warranty_years = warranty_years

    def show(self):
        print(self.name, "Rs.", self.price, "| Warranty:", self.warranty_years, "saal")

class ClothingProduct(Product):
    def __init__(self, name, price, size):
        super().__init__(name, price)
        self.size = size

    def show(self):
        print(self.name, "Rs.", self.price, "| Size:", self.size)

products = [
    ElectronicsProduct("Headphones", 1499, 1),
    ElectronicsProduct("Mouse", 599, 2),
    ClothingProduct("T-Shirt", 499, "L"),
    ClothingProduct("Jeans", 1299, "32"),
]

for p in products:
    p.show()
