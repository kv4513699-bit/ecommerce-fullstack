def login_required(func):
    def wrapper(self, user, *args, **kwargs):
        if not user["is_logged_in"]:
            print(user["name"], "pehle login karo")
            return
        print(user["name"], "login hai, aage badho")
        return func(self, user, *args, **kwargs)
    return wrapper

def log_order(func):
    def wrapper(self, user, *args, **kwargs):
        print("Order shuru...")
        result = func(self, user, *args, **kwargs)
        print("Order khatam")
        return result
    return wrapper

class Shop:
    @login_required
    @log_order
    def checkout(self, user, product, price):
        print(user["name"], "ne", product, "kharida Rs.", price)

shop = Shop()

kapil = {"name": "Kapil", "is_logged_in": True}
rahul = {"name": "Rahul", "is_logged_in": False}

shop.checkout(kapil, "Headphones", 1499)
print("---")
shop.checkout(rahul, "Keyboard", 999)
