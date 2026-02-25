from django.urls import path
from . import views

urlpatterns = [
    path("orders/", views.OrderListAPIView.as_view(), name="order-list"),
    path("orders/create-from-quote/", views.OrderCreateFromQuoteAPIView.as_view(), name="order-create-from-quote"),
    path("orders/<int:pk>/", views.OrderDetailAPIView.as_view(), name="order-detail"),
    path("orders/<int:pk>/admin/", views.OrderAdminUpdateAPIView.as_view(), name="order-admin-update"),
]
