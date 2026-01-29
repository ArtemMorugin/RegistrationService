from typing import Any

from django.contrib.auth import get_user_model

from .models import UserAction

User = get_user_model()


def log_user_action(
    *,
    user: User,
    action: str,
    payload: dict[str, Any],
) -> None:
    UserAction.objects.create(
        user=user,
        action=action,
        payload=payload,
    )
