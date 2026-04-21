from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),  # <-- This MUST be here
    path('', include('jobs.urls')),
]