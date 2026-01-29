from uuid import uuid4

from django.conf import settings
from django.db import models


class UserAction(models.Model):
    """
    Аудит действий пользователя (версионность)
    """

    class ActionType(models.TextChoices):
        SELECT_MAIN_PRODUCT = "select_main", "Выбор основного продукта"
        VIEW_EXTRA_PRODUCTS = "view_extras", "Просмотр доп. продуктов"
        SELECT_EXTRA_PRODUCT = "select_extra", "Выбор доп. продукта"
        REMOVE_EXTRA_PRODUCT = "remove_extra", "Удаление доп. продукта"

    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="actions",
    )

    action = models.CharField(
        max_length=50,
        choices=ActionType.choices,
    )

    payload = models.JSONField(
        help_text="Данные действия (id товаров, цены и т.д.)",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.user} | {self.action} | {self.created_at}"
