from rest_framework import serializers
from .models import ServiceCategory, Service


class ServiceCategorySerializer(serializers.ModelSerializer):
    """Catégorie (liste publique)."""

    class Meta:
        model = ServiceCategory
        fields = ("id", "name", "slug", "description", "order")


class ServiceListSerializer(serializers.ModelSerializer):
    """Service en liste (avec image URL)."""
    category_name = serializers.CharField(source="category.name", read_only=True)
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = Service
        fields = (
            "id",
            "name",
            "slug",
            "description",
            "category",
            "category_name",
            "base_price",
            "image",
            "image_url",
            "estimated_duration_minutes",
            "is_active",
        )

    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get("request")
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None


class ServiceDetailSerializer(ServiceListSerializer):
    """Détail service (même champs, pour extension future)."""

    class Meta(ServiceListSerializer.Meta):
        pass


class ServiceCreateUpdateSerializer(serializers.ModelSerializer):
    """CRUD Admin : création / mise à jour."""

    class Meta:
        model = Service
        fields = (
            "id",
            "category",
            "name",
            "slug",
            "description",
            "base_price",
            "image",
            "estimated_duration_minutes",
            "is_active",
        )
