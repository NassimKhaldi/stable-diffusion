# Gallery/urls.py
from django.urls import path
from .views import generate_art

urlpatterns = [
    path("", generate_art, name="generate_art"),
]
