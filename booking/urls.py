# In booking/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # <-- THIS DEFINES THE HOMEPAGE
    path('book/', views.create_booking, name='create_booking'),
    path('book/success/', views.booking_success, name='booking_success'),
    path('track/', views.track_shipment, name='track_shipment'),
    path('dashboard/', views.dashboard, name='dashboard'),
]