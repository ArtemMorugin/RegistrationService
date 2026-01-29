import pytest
from decimal import Decimal

from apps.products.models import Product, ProductRule
from apps.products.services import get_available_extra_products


@pytest.mark.django_db
def test_extra_product_visibility_and_discount():
    main = Product.objects.create(
        name="Main ticket",
        type=Product.ProductType.MAIN,
        base_price=Decimal("10000"),
    )

    extra = Product.objects.create(
        name="Workshop",
        type=Product.ProductType.EXTRA,
        base_price=Decimal("5000"),
    )

    ProductRule.objects.create(
        extra_product=extra,
        main_product=main,
        is_visible=True,
        is_selectable=True,
        price_modifier=Decimal("-1000"),
    )

    extras = get_available_extra_products([main.id])

    assert len(extras) == 1
    assert extras[0]["id"] == extra.id
    assert extras[0]["price"] == Decimal("4000")
    assert extras[0]["selectable"] is True
