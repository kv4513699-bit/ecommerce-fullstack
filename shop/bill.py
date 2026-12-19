from .cart import Cart
class BillCalculator:
    def __init__(self, cart: Cart):
        self.cart = cart
    def bill(self, delivery: int = 0):
        subtotal = self.cart.total()
        gst = int(subtotal * 0.18)
        grand_total = subtotal + delivery + gst
        return subtotal, gst, grand_total
    def print_invoice(self, order_id: str, customer: str):
        subtotal, gst, grand_total = self.bill()
        print("=" * 40)
        print("        KAPIL ELECTRONICS - INVOICE")
        print("=" * 40)
        print(f"Order ID   : {order_id}")
        print(f"Customer   : {customer}")
        print("-" * 40)
        print(f"{'Product':<15}{'Qty':<6}{'Price':<8}{'Total'}")
        print("-" * 40)
        for item in self.cart.items:
            print(f"{item.product.name:<15}{item.qty:<6}{item.product.price:<8}{item.subtotal()}")
        print("-" * 40)
        print(f"{'Subtotal':<29}{subtotal}")
        print(f"{'GST (18%)':<29}{gst}")
        print("-" * 40)
        print(f"{'GRAND TOTAL':<29}{grand_total}")
        print("=" * 40)
