from dataclasses import dataclass
from .product import Product
from .exceptions import OutOfStockError
@dataclass
class CartItem:
    product: Product
    qty: int
    def subtotal(self) -> int:
        if self.qty > self.product.stock:
            raise OutOfStockError(f"{self.product.name} stock me nahi hai")
        return self.product.price * self.qty
class Cart:
    def __init__(self):
        self.items: list[CartItem] = []
    def add(self, product: Product, qty: int):
        self.items.append(CartItem(product, qty))
    def total(self) -> int:
        return sum(item.subtotal() for item in self.items)
