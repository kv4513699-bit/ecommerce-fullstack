class Product:
    def __init__(self, id: int, name: str, price: int, stock: int):
        self.id = id
        self.name = name
        self.__price = price
        self.stock = stock
    @property
    def price(self):
        return self.__price
    @price.setter
    def price(self, value: int):
        if value < 0:
            raise ValueError("Price negative nahi ho sakta")
        self.__price = value
    def show(self):
        return f"{self.name} - Rs.{self.price} | Stock: {self.stock}"
