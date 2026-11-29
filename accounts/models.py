from django.conf import settings
from django.db import models


class Location(models.Model):
    region = models.CharField(max_length=100)
    district = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.district}, {self.region}"

class SellerProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='seller')
    phone = models.CharField(max_length=20)
    location = models.ForeignKey(
        Location,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    telegram_acc = models.CharField(max_length=255, blank=True)
    whatsapp_acc = models.CharField(max_length=255, blank=True)