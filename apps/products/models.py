from uuid import uuid4

from django.db import models


class Product(models.Model):
    class ProductType(models.TextChoices):
        MAIN = "main", "Основной"
        EXTRA = "extra", "Дополнительный"

    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)

    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    type = models.CharField(
        max_length=10,
        choices=ProductType.choices,
    )

    base_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.name


class ProductRule(models.Model):
    """
    Правило поведения дополнительного продукта
    в зависимости от выбранного основного
    """

    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)

    main_product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="rules",
        limit_choices_to={"type": Product.ProductType.MAIN},
    )

    extra_product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="conditions",
        limit_choices_to={"type": Product.ProductType.EXTRA},
    )

    is_visible = models.BooleanField(
        default=True,
        help_text="Отображать ли дополнительный товар",
    )

    is_selectable = models.BooleanField(
        default=True,
        help_text="Можно ли выбрать товар",
    )

    price_modifier = models.DecimalField(
        max_digits=7,
        decimal_places=2,
        default=0,
        help_text="Скидка или наценка (например -1500)",
    )

    class Meta:
        unique_together = ("main_product", "extra_product")

    def __str__(self) -> str:
        return f"{self.main_product} → {self.extra_product}"
