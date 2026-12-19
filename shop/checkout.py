from .cart import Cart
from .bill import BillCalculator
from .auth import login_required
class Checkout:
    @login_required
    def place_order(self, user, cart: Cart, order_id: str):
        bill = BillCalculator(cart)
        bill.print_invoice(order_id, user)
        return bill.bill()
