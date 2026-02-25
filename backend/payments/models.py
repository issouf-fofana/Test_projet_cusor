"""
Paiements : statut, mode (en ligne Stripe / à domicile), lien commande.
"""
from django.db import models
from django.conf import settings
from decimal import Decimal


class Payment(models.Model):
    """Paiement lié à une commande."""

    class Status(models.TextChoices):
        PENDING = "PENDING", "En attente"
        PAID = "PAID", "Payé"
        FAILED = "FAILED", "Échoué"
        REFUNDED = "REFUNDED", "Remboursé"
        CANCELLED = "CANCELLED", "Annulé"

    class Method(models.TextChoices):
        ONLINE = "ONLINE", "En ligne (Stripe)"
        ONSITE = "ONSITE", "À domicile"

    order = models.ForeignKey(
        "orders.Order",
        on_delete=models.CASCADE,
        related_name="payments",
    )
    amount = models.DecimalField("montant (€)", max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )
    method = models.CharField(
        max_length=20,
        choices=Method.choices,
        default=Method.ONSITE,
    )
    stripe_payment_intent_id = models.CharField(max_length=255, blank=True)
    paid_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "paiement"
        verbose_name_plural = "paiements"
        ordering = ("-created_at",)

    def __str__(self):
        return f"Paiement #{self.id} - {self.order_id} - {self.status}"
