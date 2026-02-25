from rest_framework import serializers
from .models import Payment


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = (
            "id",
            "order",
            "amount",
            "status",
            "method",
            "stripe_payment_intent_id",
            "paid_at",
            "created_at",
        )
        read_only_fields = ("status", "paid_at", "stripe_payment_intent_id")


class PaymentCreateSerializer(serializers.ModelSerializer):
    """Création paiement (admin ou client pour sa commande)."""

    class Meta:
        model = Payment
        fields = ("order", "amount", "method")
