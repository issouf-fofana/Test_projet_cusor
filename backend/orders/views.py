"""
API Commandes : liste (client/admin), détail, mise à jour admin.
Création commande depuis devis accepté (signal ou vue admin).
"""
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from users.permissions import IsAdmin, IsOwnerOrStaff
from .models import Order
from .serializers import (
    OrderListSerializer,
    OrderDetailSerializer,
    OrderAdminUpdateSerializer,
    OrderCreateFromQuoteSerializer,
)


class OrderListAPIView(generics.ListAPIView):
    """Liste : client = ses commandes, admin = toutes."""
    serializer_class = OrderListSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = Order.objects.prefetch_related("items").select_related("client", "assigned_to")
        if self.request.user.is_admin_role:
            return qs
        return qs.filter(client=self.request.user)


class OrderDetailAPIView(generics.RetrieveAPIView):
    """Détail commande (owner ou admin)."""
    queryset = Order.objects.prefetch_related("items").select_related("client", "assigned_to")
    serializer_class = OrderDetailSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrStaff]


class OrderAdminUpdateAPIView(generics.UpdateAPIView):
    """Admin : affecter employé, changer statut, date."""
    queryset = Order.objects.all()
    serializer_class = OrderAdminUpdateSerializer
    permission_classes = [IsAuthenticated, IsAdmin]


class OrderCreateFromQuoteAPIView(generics.CreateAPIView):
    """Admin : créer une commande à partir d'un devis accepté (POST { "quote_id": 1 })."""
    serializer_class = OrderCreateFromQuoteSerializer
    permission_classes = [IsAuthenticated, IsAdmin]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        order = serializer.save()
        return Response(
            OrderDetailSerializer(order).data,
            status=status.HTTP_201_CREATED,
        )
