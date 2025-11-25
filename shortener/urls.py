from django.urls import path
from .views import ShortenUrlView

urlpatterns = [
    path("", ShortenUrlView.as_view(), name="shorten"),
]
