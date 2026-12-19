from .product import Product
class ElectronicsProduct(Product):
    def __init__(self, id: int, name: str, price: int, stock: int, warranty: int):
        super().__init__(id, name, price, stock)
        self.warranty = warranty
    def show(self):
        return f"{self.name} - Rs.{self.price} | Warranty: {self.warranty} months"
