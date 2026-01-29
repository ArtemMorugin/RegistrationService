import pytest
from decimal import Decimal

from django.contrib.auth import get_user_model

from apps.products.models import Product
from apps.orders.models import OrderItem
from apps.orders.services import add_product_to_order


User = get_user_model()


@pytest.mark.django_db
def test_add_product_to_order():
    user = User.objects.create_user(
        email="test@test.ru",
        password="12345",
    )

    product = Product.objects.create(
        name="Main ticket",
        type=Product.ProductType.MAIN,
        base_price=Decimal("10000"),
    )

    add_product_to_order(
        user=user,
        product_id=product.id,
        price=Decimal("9000"),
    )

    item = OrderItem.objects.get(order__user=user, product=product)
    assert item.price == Decimal("9000")
