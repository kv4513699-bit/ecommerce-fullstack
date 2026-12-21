from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    in_stock = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Cart(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    qty = models.IntegerField(default=1)

    def total_price(self):
        return self.product.price * self.qty

    def __str__(self):
        return f"{self.product.name} x {self.qty}"
