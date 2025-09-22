# In booking/admin.py

from django.contrib import admin, messages
from .models import Shipment

class ShipmentAdmin(admin.ModelAdmin):
    list_display = ('tracking_id', 'customer', 'recipient_city', 'status', 'cost', 'created_at') # <-- CHANGED
    list_filter = ('status', 'created_at', 'recipient_city') # <-- CHANGED
    
    search_fields = ('tracking_id', 'recipient_name', 'customer__username', 'recipient_address')
    
    # Define the custom actions
    def mark_as_in_transit(self, request, queryset):
        queryset.update(status='IN_TRANSIT')
        self.message_user(request, "Selected shipments have been marked as 'In Transit'.", messages.SUCCESS)
    mark_as_in_transit.short_description = "Mark selected as In Transit"

    def mark_as_delivered(self, request, queryset):
        queryset.update(status='DELIVERED')
        self.message_user(request, "Selected shipments have been marked as 'Delivered'.", messages.SUCCESS)
    mark_as_delivered.short_description = "Mark selected as Delivered"

    # Register the actions
    actions = [mark_as_in_transit, mark_as_delivered]

# Register your models here
admin.site.register(Shipment, ShipmentAdmin)