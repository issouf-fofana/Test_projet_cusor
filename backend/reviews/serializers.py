from rest_framework import serializers
from .models import Review


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ("id", "order", "client", "service", "rating", "comment", "created_at")
        read_only_fields = ("client",)


class ReviewCreateSerializer(serializers.ModelSerializer):
    """Création avis (client, pour une commande terminée)."""

    class Meta:
        model = Review
        fields = ("order", "rating", "comment")

    def validate_order(self, value):
        if value.client != self.context["request"].user:
            raise serializers.ValidationError("Cette commande ne vous appartient pas.")
        if value.status != "COMPLETED":
            raise serializers.ValidationError("Seules les commandes terminées peuvent être notées.")
        if hasattr(value, "review") and value.review:
            raise serializers.ValidationError("Vous avez déjà laissé un avis pour cette commande.")
        return value

    def create(self, validated_data):
        validated_data["client"] = self.context["request"].user
        order = validated_data["order"]
        validated_data["service"] = order.items.first().service if order.items.exists() else None
        return super().create(validated_data)
