from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.audit.models import UserAction
from apps.audit.services import log_user_action

from .serializers import (
    ExtraProductsRequestSerializer,
    ExtraProductResponseSerializer,
)
from .services import get_available_extra_products


class AvailableExtraProductsView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        # 1. Валидация входных данных
        serializer = ExtraProductsRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        main_products = serializer.validated_data["main_products"]

        # 2. Аудит: пользователь запросил доп. товары
        log_user_action(
            user=request.user,
            action=UserAction.ActionType.VIEW_EXTRA_PRODUCTS,
            payload={
                "main_products": main_products,
            },
        )

        # 3. Бизнес-логика
        extras = get_available_extra_products(main_products)

        # 4. Ответ
        response_serializer = ExtraProductResponseSerializer(
            extras,
            many=True,
        )

        return Response(response_serializer.data)
