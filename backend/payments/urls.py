from django.urls import path
from . import views

urlpatterns = [
    path("payments/", views.PaymentListAPIView.as_view(), name="payment-list"),
    path("payments/create/", views.PaymentCreateAPIView.as_view(), name="payment-create"),
    path("payments/<int:pk>/", views.PaymentDetailAPIView.as_view(), name="payment-detail"),
]
