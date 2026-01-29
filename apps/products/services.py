from decimal import Decimal
from uuid import UUID

from django.db.models import QuerySet

from .models import Product, ProductRule


class ExtraProductDTO(dict):
    """
    DTO для передачи доп. товара в API
    """

    id: UUID
    name: str
    price: Decimal
    selectable: bool


def get_available_extra_products(
    selected_main_product_ids: list[UUID],
) -> list[ExtraProductDTO]:
    """
    Возвращает список доступных дополнительных товаров
    с учётом выбранных основных
    """

    main_products: QuerySet[Product] = Product.objects.filter(
        id__in=selected_main_product_ids,
        type=Product.ProductType.MAIN,
        is_active=True,
    )

    extras: QuerySet[Product] = Product.objects.filter(
        type=Product.ProductType.EXTRA,
        is_active=True,
    )

    result: list[ExtraProductDTO] = []

    for extra in extras:
        rules = ProductRule.objects.filter(
            main_product__in=main_products,
            extra_product=extra,
        )

        # Если хотя бы одно правило запрещает показ — скрываем
        is_visible = all(rule.is_visible for rule in rules)

        if not is_visible:
            continue

        # Если хотя бы одно правило запрещает выбор — блокируем
        is_selectable = all(rule.is_selectable for rule in rules)

        # Цена = базовая + сумма модификаторов
        price_modifier = sum(
            (rule.price_modifier for rule in rules),
            Decimal("0"),
        )

        price = extra.base_price + price_modifier

        result.append(
            ExtraProductDTO(
                id=extra.id,
                name=extra.name,
                price=price,
                selectable=is_selectable,
            )
        )

    return result
