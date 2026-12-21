from rest_framework import serializers
from .models import Product, Cart

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class CartSerializer(serializers.ModelSerializer):
    total_price = serializers.ReadOnlyField()
    product_name = serializers.ReadOnlyField(source='product.name')
    class Meta:
        model = Cart
        fields = ['id', 'product', 'product_name', 'qty', 'total_price']
