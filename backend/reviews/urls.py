from django.urls import path
from . import views

urlpatterns = [
    path("reviews/", views.ReviewListAPIView.as_view(), name="review-list"),
    path("reviews/create/", views.ReviewCreateAPIView.as_view(), name="review-create"),
    path("reviews/rating/", views.ServiceRatingAPIView.as_view(), name="service-rating"),
]
