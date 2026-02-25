"""
Commandes : créées à partir d'un devis accepté, affectation employé, statuts.
"""
from django.db import models
from django.conf import settings


class Order(models.Model):
    """Commande : lien devis, client, employé affecté, statut."""

    class Status(models.TextChoices):
        PENDING = "PENDING", "En attente"
        IN_PROGRESS = "IN_PROGRESS", "En cours"
        COMPLETED = "COMPLETED", "Terminé"
        CANCELLED = "CANCELLED", "Annulé"

    quote = models.OneToOneField(
        "quotes.Quote",
        on_delete=models.PROTECT,
        related_name="order",
        null=True,
        blank=True,
    )
    client = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="orders",
    )
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_orders",
        limit_choices_to={"role": "STAFF"},
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )
    scheduled_date = models.DateField("date prévue", null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "commande"
        verbose_name_plural = "commandes"
        ordering = ("-created_at",)

    def __str__(self):
        return f"Commande #{self.id} - {self.client.email}"


class OrderItem(models.Model):
    """Ligne de commande (copie des infos du devis pour historique)."""

    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    service_name = models.CharField("nom du service", max_length=200)
    quantity = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    # Référence optionnelle au service (peut être supprimé plus tard)
    service = models.ForeignKey(
        "services.Service",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="order_items",
    )

    class Meta:
        verbose_name = "ligne de commande"
        verbose_name_plural = "lignes de commande"

    @property
    def line_total(self):
        return self.unit_price * self.quantity
