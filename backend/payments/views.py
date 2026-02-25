"""
API Paiements : liste par commande, création, statut. Stripe (optionnel) à brancher.
"""
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from users.permissions import IsAdmin, IsOwnerOrStaff
from .models import Payment
from .serializers import PaymentSerializer, PaymentCreateSerializer


class PaymentListAPIView(generics.ListAPIView):
    """Liste des paiements (filtre par order_id en query param)."""
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = Payment.objects.select_related("order")
        order_id = self.request.query_params.get("order_id")
        if order_id:
            qs = qs.filter(order_id=order_id)
        if not self.request.user.is_admin_role:
            qs = qs.filter(order__client=self.request.user)
        return qs


class PaymentCreateAPIView(generics.CreateAPIView):
    """Créer un paiement (commande)."""
    queryset = Payment.objects.all()
    serializer_class = PaymentCreateSerializer
    permission_classes = [IsAuthenticated]


class PaymentDetailAPIView(generics.RetrieveAPIView):
    """Détail paiement."""
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated, IsAdmin]
