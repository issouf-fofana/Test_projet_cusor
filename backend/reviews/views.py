"""
API Avis : créer (client), liste par service ou commande, moyenne par service.
"""
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from django.db.models import Avg, Count

from .models import Review
from .serializers import ReviewSerializer, ReviewCreateSerializer


class ReviewCreateAPIView(generics.CreateAPIView):
    """Client : laisser un avis sur une commande terminée."""
    queryset = Review.objects.all()
    serializer_class = ReviewCreateSerializer
    permission_classes = [IsAuthenticated]


class ReviewListAPIView(generics.ListAPIView):
    """Liste des avis (filtre service_id ou order_id)."""
    serializer_class = ReviewSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        qs = Review.objects.select_related("order", "client", "service")
        service_id = self.request.query_params.get("service_id")
        order_id = self.request.query_params.get("order_id")
        if service_id:
            qs = qs.filter(service_id=service_id)
        if order_id:
            qs = qs.filter(order_id=order_id)
        return qs


class ServiceRatingAPIView(generics.GenericAPIView):
    """Moyenne des notes pour un service (GET ?service_id=1)."""
    permission_classes = [AllowAny]

    def get(self, request):
        service_id = request.query_params.get("service_id")
        if not service_id:
            return Response({"average": None, "count": 0})
        agg = Review.objects.filter(service_id=service_id).aggregate(
            average=Avg("rating"),
            count=Count("id"),
        )
        return Response({
            "service_id": int(service_id),
            "average": round(float(agg["average"] or 0), 2),
            "count": agg["count"],
        })
