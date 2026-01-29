from uuid import uuid4

from django.conf import settings
from django.db import models

from apps.products.models import Product


class Order(models.Model):
    """
    Текущая корзина пользователя (snapshot выбора)
    """

    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="order",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"Order {self.id} ({self.user})"


class OrderItem(models.Model):
    """
    Товар в корзине пользователя
    """

    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items",
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Цена на момент добавления",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("order", "product")
