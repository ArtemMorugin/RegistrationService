from rest_framework import serializers


class AddToOrderSerializer(serializers.Serializer):
    product_id = serializers.UUIDField()
    price = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
    )
