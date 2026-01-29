from django.urls import path

from .views import AvailableExtraProductsView

urlpatterns = [
    path(
        "extras/",
        AvailableExtraProductsView.as_view(),
        name="available-extra-products",
    ),
]
