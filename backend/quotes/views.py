"""
API Devis : création par client, liste (client/admin), détail, mise à jour admin.
"""
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from users.permissions import IsAdmin, IsOwnerOrStaff
from .models import Quote
from .serializers import (
    QuoteCreateSerializer,
    QuoteListSerializer,
    QuoteDetailSerializer,
    QuoteAdminUpdateSerializer,
)


class QuoteCreateAPIView(generics.CreateAPIView):
    """Client : créer une demande de devis."""
    queryset = Quote.objects.all()
    serializer_class = QuoteCreateSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(client=self.request.user)


class QuoteListAPIView(generics.ListAPIView):
    """Liste des devis : client voit les siens, admin voit tous."""
    serializer_class = QuoteListSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = Quote.objects.prefetch_related("items__service")
        if self.request.user.is_admin_role:
            return qs
        return qs.filter(client=self.request.user)


class QuoteDetailAPIView(generics.RetrieveAPIView):
    """Détail d'un devis (owner ou admin)."""
    queryset = Quote.objects.prefetch_related("items__service")
    serializer_class = QuoteDetailSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrStaff]


class QuoteAdminUpdateAPIView(generics.UpdateAPIView):
    """Admin : modifier statut, montant, remise, notes."""
    queryset = Quote.objects.all()
    serializer_class = QuoteAdminUpdateSerializer
    permission_classes = [IsAuthenticated, IsAdmin]
