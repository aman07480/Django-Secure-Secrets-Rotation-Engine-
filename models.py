# security/models.py
from django.db import models
from django.utils import timezone
import secrets

class SecretKey(models.Model):
    name = models.CharField(max_length=100)
    current_secret = models.CharField(max_length=128)
    previous_secret = models.CharField(max_length=128, blank=True, null=True)
    rotated_at = models.DateTimeField(default=timezone.now)
    grace_minutes = models.IntegerField(default=10)  # old key valid for 10 min

    def rotate(self):
        self.previous_secret = self.current_secret
        self.current_secret = secrets.token_hex(32)
        self.rotated_at = timezone.now()
        self.save()
