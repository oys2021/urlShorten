from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone
import uuid
User = get_user_model()

class ShortURL(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    long_url = models.URLField()
    short_key = models.CharField(max_length=50, unique=True)
    is_custom = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    clicks = models.PositiveIntegerField(default=0)
    link_type=models.CharField(max_length=50,choices=[("Public Link","Public Link"),("Public Link(Logged-in Only)","Public Link(Logged-in Only)"),("Password Protected","Password Protected ")],default="Public Link")

    class Meta:
        indexes = [
            models.Index(fields=['short_key']), 
        ]

    def __str__(self):
        return f"{self.short_key} -> {self.long_url}"

    def is_expired(self):
        if not self.expires_at:
            return False
        return timezone.now() > self.expires_at

