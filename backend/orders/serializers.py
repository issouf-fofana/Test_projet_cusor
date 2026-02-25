from rest_framework import serializers
from users.serializers import UserSerializer
from .models import Order, OrderItem


class OrderItemSerializer(serializers.ModelSerializer):
    line_total = serializers.SerializerMethodField()

    class Meta:
        model = OrderItem
        fields = ("id", "service_name", "quantity", "unit_price", "line_total")

    def get_line_total(self, obj):
        return obj.unit_price * obj.quantity


class OrderListSerializer(serializers.ModelSerializer):
    """Liste commandes (client ou admin)."""
    items = OrderItemSerializer(many=True, read_only=True)
    client_email = serializers.EmailField(source="client.email", read_only=True)
    assigned_email = serializers.EmailField(source="assigned_to.email", read_only=True, allow_null=True)

    class Meta:
        model = Order
        fields = (
            "id",
            "quote",
            "client",
            "client_email",
            "assigned_to",
            "assigned_email",
            "status",
            "scheduled_date",
            "notes",
            "items",
            "created_at",
            "updated_at",
        )


class OrderDetailSerializer(OrderListSerializer):
    pass


class OrderAdminUpdateSerializer(serializers.ModelSerializer):
    """Admin : affectation employé, statut, date prévue."""

    class Meta:
        model = Order
        fields = ("assigned_to", "status", "scheduled_date", "notes")


class OrderCreateFromQuoteSerializer(serializers.Serializer):
    """Création commande depuis un devis accepté (quote_id)."""
    quote_id = serializers.IntegerField()

    def validate_quote_id(self, value):
        from quotes.models import Quote
        try:
            quote = Quote.objects.get(pk=value)
        except Quote.DoesNotExist:
            raise serializers.ValidationError("Devis introuvable.")
        if quote.status != Quote.Status.ACCEPTED:
            raise serializers.ValidationError("Le devis doit être accepté.")
        if hasattr(quote, "order") and quote.order:
            raise serializers.ValidationError("Une commande existe déjà pour ce devis.")
        return value

    def create(self, validated_data):
        from quotes.models import Quote, QuoteItem
        quote = Quote.objects.get(pk=validated_data["quote_id"])
        order = Order.objects.create(
            quote=quote,
            client=quote.client,
            status=Order.Status.PENDING,
            scheduled_date=quote.preferred_date,
            notes=quote.comments or "",
        )
        for item in quote.items.all():
            OrderItem.objects.create(
                order=order,
                service=item.service,
                service_name=item.service.name,
                quantity=item.quantity,
                unit_price=item.unit_price,
            )
        quote.status = Quote.Status.CONVERTED
        quote.save(update_fields=["status"])
        return order
