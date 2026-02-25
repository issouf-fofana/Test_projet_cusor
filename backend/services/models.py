"""
Modèles : Catégorie de services et Service (ménage, cuisine, repassage, etc.).
"""
from django.db import models


class ServiceCategory(models.Model):
    """Catégorie : ménage, cuisine, repassage, entretien, etc."""

    name = models.CharField("nom", max_length=100)
    slug = models.SlugField(unique=True, max_length=100)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField("ordre d'affichage", default=0)
    is_active = models.BooleanField("actif", default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "catégorie de service"
        verbose_name_plural = "catégories de services"
        ordering = ("order", "name")

    def __str__(self):
        return self.name


class Service(models.Model):
    """Prestation : nom, description, catégorie, prix, image, durée."""

    category = models.ForeignKey(
        ServiceCategory,
        on_delete=models.PROTECT,
        related_name="services",
        null=True,
        blank=True,
    )
    name = models.CharField("nom", max_length=200)
    slug = models.SlugField(unique=True, max_length=200)
    description = models.TextField("description")
    base_price = models.DecimalField("prix de base (€)", max_digits=10, decimal_places=2)
    image = models.ImageField("image", upload_to="services/", blank=True, null=True)
    estimated_duration_minutes = models.PositiveIntegerField("durée estimée (minutes)", default=60)
    is_active = models.BooleanField("actif", default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "service"
        verbose_name_plural = "services"
        ordering = ("category", "name")

    def __str__(self):
        return self.name
