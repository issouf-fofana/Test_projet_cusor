"""
Dashboard Admin : stats (clients, commandes, revenus), devis en attente, services les plus demandés.
Données prêtes pour graphiques (Chart.js côté frontend).
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count, Sum
from django.utils import timezone
from datetime import timedelta

from users.permissions import IsAdmin
from users.models import User
from orders.models import Order
from quotes.models import Quote
from payments.models import Payment
from services.models import Service


class DashboardStatsAPIView(APIView):
    """Stats globales : nombre clients, commandes, revenus mensuels, devis en attente."""
    permission_classes = [IsAuthenticated, IsAdmin]

    def get(self, request):
        # Clients (rôle CLIENT)
        total_clients = User.objects.filter(role=User.Role.CLIENT).count()
        # Commandes
        total_orders = Order.objects.count()
        # Revenus du mois (paiements payés)
        start_of_month = timezone.now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        monthly_revenue = Payment.objects.filter(
            status=Payment.Status.PAID,
            paid_at__gte=start_of_month,
        ).aggregate(total=Sum("amount"))["total"] or 0
        # Devis en attente
        pending_quotes = Quote.objects.filter(status=Quote.Status.PENDING).count()
        # Commandes du mois
        orders_this_month = Order.objects.filter(created_at__gte=start_of_month).count()

        return Response({
            "total_clients": total_clients,
            "total_orders": total_orders,
            "orders_this_month": orders_this_month,
            "monthly_revenue": float(monthly_revenue),
            "pending_quotes": pending_quotes,
        })


class DashboardTopServicesAPIView(APIView):
    """Services les plus demandés (via lignes de devis ou commandes)."""
    permission_classes = [IsAuthenticated, IsAdmin]

    def get(self, request):
        from quotes.models import QuoteItem
        top = (
            QuoteItem.objects.values("service__id", "service__name")
            .annotate(count=Count("id"))
            .order_by("-count")[:10]
        )
        return Response({
            "items": [
                {"service_id": x["service__id"], "service_name": x["service__name"], "count": x["count"]}
                for x in top
            ],
        })


class DashboardChartDataAPIView(APIView):
    """Données pour graphiques : revenus par mois (12 derniers mois)."""
    permission_classes = [IsAuthenticated, IsAdmin]

    def get(self, request):
        from django.db.models.functions import TruncMonth
        from django.db.models import Sum

        twelve_months_ago = timezone.now() - timedelta(days=365)
        monthly = (
            Payment.objects.filter(status=Payment.Status.PAID, paid_at__gte=twelve_months_ago)
            .annotate(month=TruncMonth("paid_at"))
            .values("month")
            .annotate(total=Sum("amount"))
            .order_by("month")
        )
        return Response({
            "labels": [m["month"].strftime("%Y-%m") for m in monthly],
            "data": [float(m["total"]) for m in monthly],
        })
