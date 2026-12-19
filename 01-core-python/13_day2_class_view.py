# Day 2 - Class View Test
from shop.validator import Validator, InvalidEmailError

v = Validator()

# 1. Email check
try:
    v.check_email("kapil@gmail.com")
    v.check_email("kapil-gmail")
except InvalidEmailError as e:
    print(e)

# 2. Product code check
try:
    v.check_product_code("PROD-101")
    v.check_product_code("101")
except Exception as e:
    print(e)

# 3. File save
v.safe_save_order("test-order.txt", "Order: Headphones x 1")
