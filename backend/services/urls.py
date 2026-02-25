from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Router optionnel pour admin (on garde des vues explicites pour clarté)
urlpatterns = [
    path("categories/", views.CategoryListAPIView.as_view(), name="categories-list"),
    path("services/", views.ServiceListAPIView.as_view(), name="services-list"),
    path("services/<slug:slug>/", views.ServiceDetailAPIView.as_view(), name="service-detail"),
    # Admin
    path("admin/services/", views.ServiceCreateAPIView.as_view(), name="admin-service-create"),
    path("admin/services/<int:pk>/", views.ServiceUpdateDestroyAPIView.as_view(), name="admin-service-update"),
]
