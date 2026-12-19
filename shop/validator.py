# Day 2 - Class View - Validator

import re

class InvalidEmailError(Exception):
    pass

class InvalidProductCodeError(Exception):
    pass

class Validator:
    # Class variable - sab ke liye ek hi pattern
    email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    code_pattern = r"^PROD-\d{3}$"

    def check_email(self, email: str):
        # self matlab is Validator wala object
        if not re.match(self.email_pattern, email):
            raise InvalidEmailError(f"Galat email hai: {email}")
        print(f"Email sahi hai: {email}")
        return True

    def check_product_code(self, code: str):
        if not re.match(self.code_pattern, code):
            raise InvalidProductCodeError(f"Galat code hai: {code}")
        print(f"Code sahi hai: {code}")
        return True

    def safe_save_order(self, filename: str, data: str):
        try:
            with open(filename, "w") as f:
                f.write(data)
            print(f"Save ho gaya: {filename}")
        except Exception as e:
            print(f"Save nahi hua: {e}")
        finally:
            print("File ka kaam khatam")
