"""
Devis personnalisés : sélection de services, date, durée, adresse, estimation.
Statuts : En attente, Accepté, Refusé, Converti en commande.
"""
from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator
from decimal import Decimal


class Quote(models.Model):
    """Devis : client, date souhaitée, durée, adresse, commentaires, statut."""

    class Status(models.TextChoices):
        PENDING = "PENDING", "En attente"
        ACCEPTED = "ACCEPTED", "Accepté"
        REFUSED = "REFUSED", "Refusé"
        CONVERTED = "CONVERTED", "Converti en commande"

    client = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="quotes",
        limit_choices_to={"role": "CLIENT"},
    )
    preferred_date = models.DateField("date souhaitée")
    duration_hours = models.DecimalField(
        "durée (heures)",
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.5"))],
    )
    address = models.CharField("adresse", max_length=255)
    city = models.CharField("ville", max_length=100, blank=True)
    postal_code = models.CharField("code postal", max_length=20, blank=True)
    comments = models.TextField("commentaires", blank=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )
    # Prix final (modifiable par admin, remise)
    total_amount = models.DecimalField(
        "montant total (€)",
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
    )
    discount_amount = models.DecimalField(
        "remise (€)",
        max_digits=10,
        decimal_places=2,
        default=Decimal("0"),
    )
    admin_notes = models.TextField("notes admin", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "devis"
        verbose_name_plural = "devis"
        ordering = ("-created_at",)

    def __str__(self):
        return f"Devis #{self.id} - {self.client.email}"


class QuoteItem(models.Model):
    """Ligne de devis : service + quantité (optionnel) pour calcul."""

    quote = models.ForeignKey(Quote, on_delete=models.CASCADE, related_name="items")
    service = models.ForeignKey(
        "services.Service",
        on_delete=models.PROTECT,
        related_name="quote_items",
    )
    quantity = models.PositiveIntegerField("quantité", default=1)
    unit_price = models.DecimalField(
        "prix unitaire (€)",
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0"))],
    )

    class Meta:
        verbose_name = "ligne de devis"
        verbose_name_plural = "lignes de devis"
        unique_together = [["quote", "service"]]

    @property
    def line_total(self):
        return self.unit_price * self.quantity
