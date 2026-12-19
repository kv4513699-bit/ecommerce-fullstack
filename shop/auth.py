def login_required(func):
    def wrapper(self, user, *args, **kwargs):
        if not user:
            print("Pehle login karo!")
            return None
        return func(self, user, *args, **kwargs)
    return wrapper
