from rest_framework import serializers
from .models import Quote, QuoteItem
from services.serializers import ServiceListSerializer


class QuoteItemSerializer(serializers.ModelSerializer):
    """Ligne de devis (lecture)."""
    service_detail = ServiceListSerializer(source="service", read_only=True)
    line_total = serializers.SerializerMethodField()

    class Meta:
        model = QuoteItem
        fields = ("id", "service", "service_detail", "quantity", "unit_price", "line_total")

    def get_line_total(self, obj):
        return obj.unit_price * obj.quantity


class QuoteItemWriteSerializer(serializers.ModelSerializer):
    """Ligne de devis (écriture : service_id, quantity)."""

    class Meta:
        model = QuoteItem
        fields = ("service", "quantity")


class QuoteListSerializer(serializers.ModelSerializer):
    """Liste des devis (client ou admin)."""
    items = QuoteItemSerializer(many=True, read_only=True)

    class Meta:
        model = Quote
        fields = (
            "id",
            "client",
            "preferred_date",
            "duration_hours",
            "address",
            "city",
            "postal_code",
            "comments",
            "status",
            "total_amount",
            "discount_amount",
            "admin_notes",
            "items",
            "created_at",
            "updated_at",
        )


class QuoteCreateSerializer(serializers.ModelSerializer):
    """Création devis par le client : services, date, durée, adresse."""
    items = QuoteItemWriteSerializer(many=True)

    class Meta:
        model = Quote
        fields = (
            "preferred_date",
            "duration_hours",
            "address",
            "city",
            "postal_code",
            "comments",
            "items",
        )

    def create(self, validated_data):
        items_data = validated_data.pop("items")
        quote = Quote.objects.create(client=self.context["request"].user, **validated_data)
        from services.models import Service
        for item in items_data:
            service = item["service"]
            qty = item.get("quantity", 1)
            QuoteItem.objects.create(
                quote=quote,
                service=service,
                quantity=qty,
                unit_price=service.base_price,
            )
        # Estimation automatique
        quote.total_amount = sum(
            (i.unit_price * i.quantity for i in quote.items.all()),
            __import__("decimal").Decimal("0"),
        )
        quote.save(update_fields=["total_amount"])
        return quote


class QuoteDetailSerializer(QuoteListSerializer):
    """Détail devis (idem liste pour l'instant)."""
    pass


class QuoteAdminUpdateSerializer(serializers.ModelSerializer):
    """Admin : modifier prix total, remise, statut, notes."""

    class Meta:
        model = Quote
        fields = ("status", "total_amount", "discount_amount", "admin_notes")
