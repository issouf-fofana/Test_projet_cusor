from django.urls import path
from . import views

urlpatterns = [
    path("dashboard/stats/", views.DashboardStatsAPIView.as_view(), name="dashboard-stats"),
    path("dashboard/top-services/", views.DashboardTopServicesAPIView.as_view(), name="dashboard-top-services"),
    path("dashboard/chart-data/", views.DashboardChartDataAPIView.as_view(), name="dashboard-chart-data"),
]
