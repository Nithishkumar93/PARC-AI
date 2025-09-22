# In booking/forms.py
from django import forms # <-- ADD THIS IMPORT LINE
from .models import Shipment

class ShipmentForm(forms.ModelForm):
    class Meta:
        model = Shipment
        fields = ['sender_address', 'recipient_name', 'recipient_address', 'recipient_city', 'parcel_weight_kg']
        widgets = {
            'sender_address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'recipient_name': forms.TextInput(attrs={'class': 'form-control'}),
            'recipient_address': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'recipient_city': forms.TextInput(attrs={'class': 'form-control'}),
            'parcel_weight_kg': forms.NumberInput(attrs={'class': 'form-control'}),
        }