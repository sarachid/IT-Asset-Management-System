from django.db import models

class Asset(models.Model):
    asset_name = models.CharField(max_length=100)
    asset_type = models.CharField(max_length=50)   # Laptop, Monitor, Phone
    serial_number = models.CharField(max_length=100, unique=True)
    assigned_to = models.CharField(max_length=100, blank=True, null=True)
    status = models.CharField(max_length=50, default="Available")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.asset_name