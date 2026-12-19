from shop.electronics import ElectronicsProduct
from shop.cart import Cart
from shop.checkout import Checkout
from shop.store import save_order

if __name__ == "__main__":
    headphones = ElectronicsProduct(1, "Headphones", 1499, 10, 12)
    keyboard = ElectronicsProduct(2, "Keyboard", 999, 20, 6)

    cart = Cart()
    cart.add(headphones, 1)
    cart.add(keyboard, 2)

    checkout = Checkout()
    subtotal, gst, grand_total = checkout.place_order("Kapil Verma", cart, "ORD-1001")

    save_order("ORD-1001", "Kapil Verma", [
        {"name": "Headphones", "qty": 1, "price": 1499},
        {"name": "Keyboard", "qty": 2, "price": 999},
    ], grand_total)
