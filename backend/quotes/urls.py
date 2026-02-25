from django.urls import path
from . import views

urlpatterns = [
    path("quotes/", views.QuoteCreateAPIView.as_view(), name="quote-create"),
    path("quotes/list/", views.QuoteListAPIView.as_view(), name="quote-list"),
    path("quotes/<int:pk>/", views.QuoteDetailAPIView.as_view(), name="quote-detail"),
    path("quotes/<int:pk>/admin/", views.QuoteAdminUpdateAPIView.as_view(), name="quote-admin-update"),
]
