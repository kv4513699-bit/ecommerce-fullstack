# Day 3 - Class View - Abstract Payment

from abc import ABC, abstractmethod

class Payment(ABC):
    # Ye naksha hai, iska object nahi banega
    # Har bete ko pay() banana hi padega

    @abstractmethod
    def pay(self, amount: int):
        pass

class UPIPayment(Payment):
    def pay(self, amount: int):
        print(f"UPI se Rs.{amount} pay ho gaya")
        return True

class CODPayment(Payment):
    def pay(self, amount: int):
        print(f"COD - Rs.{amount} delivery pe dena hai")
        return True

class CheckoutWithPayment:
    def __init__(self, payment: Payment):
        # Yahan Payment type ka koi bhi beta aa sakta hai - UPI ya COD
        self.payment = payment

    def checkout(self, amount: int):
        print(f"Total: Rs.{amount}")
        self.payment.pay(amount)
        print("Order pakka ho gaya!")
