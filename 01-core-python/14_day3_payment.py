# Day 3 - Test
from shop.payment import UPIPayment, CODPayment, CheckoutWithPayment, Payment

# Ye chalaya to error aayega, kyunki Payment naksha hai
# p = Payment()

# UPI se
print("--- UPI wala customer ---")
c1 = CheckoutWithPayment(UPIPayment())
c1.checkout(4126)

# COD se
print("\n--- COD wala customer ---")
c2 = CheckoutWithPayment(CODPayment())
c2.checkout(4126)
