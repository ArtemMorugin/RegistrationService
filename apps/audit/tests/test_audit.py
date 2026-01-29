import pytest

from django.contrib.auth import get_user_model

from apps.audit.models import UserAction
from apps.audit.services import log_user_action


User = get_user_model()


@pytest.mark.django_db
def test_audit_log_created():
    user = User.objects.create_user(
        email="audit@test.ru",
        password="12345",
    )

    log_user_action(
        user=user,
        action=UserAction.ActionType.VIEW_EXTRA_PRODUCTS,
        payload={"test": True},
    )

    assert UserAction.objects.count() == 1
