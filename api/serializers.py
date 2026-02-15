from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name", "description", "price", "is_banned", "created_at"]
        read_only_fields = ["id", "is_banned", "created_at"]
