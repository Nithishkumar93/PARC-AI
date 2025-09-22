# In parcel_project/urls.py
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from booking import views as booking_views

# --- ADD THESE LINES TO CUSTOMIZE THE ADMIN TITLES ---
admin.site.site_header = "PARC-AI Administration"
admin.site.site_title = "PARC-AI Admin Portal"
admin.site.index_title = "Welcome to the PARC-AI Portal"
# --- END OF ADDED CODE ---

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('signup/', booking_views.sign_up, name='signup'),
    
    # This line is the most important part for routing to your app
    path('', include('booking.urls')),
]