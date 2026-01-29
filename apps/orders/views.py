from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.audit.models import UserAction
from apps.audit.services import log_user_action

from .serializers import AddToOrderSerializer
from .services import add_product_to_order


class AddToOrderView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = AddToOrderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        add_product_to_order(
            user=request.user,
            product_id=serializer.validated_data["product_id"],
            price=serializer.validated_data["price"],
        )

        log_user_action(
            user=request.user,
            action=UserAction.ActionType.SELECT_EXTRA_PRODUCT,
            payload=serializer.validated_data,
        )

        return Response({"status": "ok"})
