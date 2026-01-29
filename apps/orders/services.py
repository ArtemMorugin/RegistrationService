from decimal import Decimal
from uuid import UUID

from django.db import transaction

from apps.products.models import Product

from .models import Order, OrderItem


@transaction.atomic
def get_or_create_order(user) -> Order:
    order, _ = Order.objects.get_or_create(user=user)
    return order


@transaction.atomic
def add_product_to_order(
    *,
    user,
    product_id: UUID,
    price: Decimal,
) -> None:
    order = get_or_create_order(user)

    product = Product.objects.get(id=product_id)

    OrderItem.objects.update_or_create(
        order=order,
        product=product,
        defaults={"price": price},
    )
