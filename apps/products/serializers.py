from rest_framework import serializers


class ExtraProductsRequestSerializer(serializers.Serializer):
    main_products = serializers.ListField(
        child=serializers.UUIDField(),
        allow_empty=False,
    )


class ExtraProductResponseSerializer(serializers.Serializer):
    id = serializers.UUIDField()
    name = serializers.CharField()
    price = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
    )
    selectable = serializers.BooleanField()
