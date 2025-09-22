
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import Shipment
from .forms import ShipmentForm
import datetime

def home(request):
    """
    Displays the homepage.
    """
    return render(request, 'booking/home.html')

@login_required
def create_booking(request):
    """
    Handles the creation of a new shipment.
    Requires the user to be logged in.
    """
    if request.method == 'POST':
        form = ShipmentForm(request.POST)
        if form.is_valid():
            shipment = form.save(commit=False)
            shipment.customer = request.user
            
            base_rate = 50.00
            cost_per_kg = 20.00
            shipment.cost = base_rate + (float(shipment.parcel_weight_kg) * cost_per_kg)

            shipment.save()
            
            timestamp = datetime.datetime.now().strftime('%Y%m%d%H%M')
            shipment.tracking_id = f'PN{timestamp}{shipment.id}'
            
            shipment.save()
            
            return redirect('booking_success')
    else:
        form = ShipmentForm()
        
    return render(request, 'booking/create_booking.html', {'form': form})

def booking_success(request):
    """
    Displays a success message after a booking is confirmed.
    """
    return render(request, 'booking/booking_success.html')
# In booking/views.py

# In booking/views.py

@login_required
def create_booking(request):
    if request.method == 'POST':
        form = ShipmentForm(request.POST)
        if form.is_valid():
            shipment = form.save(commit=False)
            shipment.customer = request.user
            
            base_rate = 50.00
            cost_per_kg = 20.00
            shipment.cost = base_rate + (float(shipment.parcel_weight_kg) * cost_per_kg)

            shipment.save()
            
            timestamp = datetime.datetime.now().strftime('%Y%m%d%H%M')
            shipment.tracking_id = f'PN{timestamp}{shipment.id}'
            
            shipment.save()
            
            messages.success(request, f'Your parcel has been booked! The tracking ID is {shipment.tracking_id}.')
            return redirect('booking_success')
    
    # ADD THIS 'ELSE' BLOCK BACK
    else:
        # This part creates the empty form when the user first visits the page
        form = ShipmentForm()
        
    return render(request, 'booking/create_booking.html', {'form': form})

def track_shipment(request):
    """
    Allows anyone to track a shipment using a tracking ID.
    """
    shipment = None
    error_message = None
    tracking_id_query = request.GET.get('tracking_id')

    if tracking_id_query:
        try:
            shipment = Shipment.objects.get(tracking_id__iexact=tracking_id_query)
        except Shipment.DoesNotExist:
            error_message = "No shipment found with that tracking ID. Please check the ID and try again."

    context = {
        'shipment': shipment,
        'error_message': error_message
    }
    return render(request, 'booking/track_shipment.html', context)

@login_required
def dashboard(request):
    """
    Displays a list of shipments for the currently logged-in user.
    """
    shipments = Shipment.objects.filter(customer=request.user).order_by('-created_at')
    context = {'shipments': shipments}
    return render(request, 'booking/dashboard.html', context)
def sign_up(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save() # Save the new user
            login(request, user) # Log the user in automatically
            return redirect('home') # Redirect to the homepage
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})
