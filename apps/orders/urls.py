from django.urls import path

from .views import AddToOrderView

urlpatterns = [
    path("add/", AddToOrderView.as_view(), name="order-add"),
]
