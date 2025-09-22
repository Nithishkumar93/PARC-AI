# In booking/models.py
from django.db import models
from django.contrib.auth.models import User

class Shipment(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending Pickup'),
        ('IN_TRANSIT', 'In Transit'),
        ('DELIVERED', 'Delivered'),
        ('CANCELLED', 'Cancelled'),
    ]

    tracking_id = models.CharField(max_length=20, unique=True, blank=True)
    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    sender_address = models.TextField()
    recipient_name = models.CharField(max_length=100)
    recipient_address = models.TextField()
    recipient_city = models.CharField(max_length=100, blank=True) # <-- ADDED THIS LINE
    parcel_weight_kg = models.DecimalField(max_digits=5, decimal_places=2)
    cost = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True) # <-- Re-added null/blank
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.tracking_id