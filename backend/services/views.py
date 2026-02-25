"""
API Services : liste publique (filtrage, recherche), CRUD admin.
"""
from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

from users.permissions import IsAdmin
from .models import ServiceCategory, Service
from .serializers import (
    ServiceCategorySerializer,
    ServiceListSerializer,
    ServiceDetailSerializer,
    ServiceCreateUpdateSerializer,
)


class CategoryListAPIView(generics.ListAPIView):
    """Liste des catégories actives (public)."""
    queryset = ServiceCategory.objects.filter(is_active=True)
    serializer_class = ServiceCategorySerializer
    permission_classes = [AllowAny]


class ServiceListAPIView(generics.ListAPIView):
    """Liste des services actifs, filtrage par catégorie, recherche."""
    queryset = Service.objects.filter(is_active=True).select_related("category")
    serializer_class = ServiceListSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ["category", "category__slug"]
    search_fields = ["name", "description"]


class ServiceDetailAPIView(generics.RetrieveAPIView):
    """Détail d'un service (public)."""
    queryset = Service.objects.filter(is_active=True).select_related("category")
    serializer_class = ServiceDetailSerializer
    permission_classes = [AllowAny]
    lookup_field = "slug"


# --- Admin CRUD ---
class ServiceCreateAPIView(generics.CreateAPIView):
    queryset = Service.objects.all()
    serializer_class = ServiceCreateUpdateSerializer
    permission_classes = [IsAuthenticated, IsAdmin]


class ServiceUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Service.objects.all()
    serializer_class = ServiceCreateUpdateSerializer
    permission_classes = [IsAuthenticated, IsAdmin]
