from rest_framework import serializers
from .models import Order


class OrderSerializer(serializers.ModelSerializer):
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = ["id", "customer", "quantity", "unit_price", "status", "total_price"]
        read_only_fields = ["id", "status"]

    def get_total_price(self, obj):
        return str(obj.total_price())

    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError("Quantity must be greater than 0.")
        return value
