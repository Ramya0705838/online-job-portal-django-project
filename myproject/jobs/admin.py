from django.contrib import admin
from .models import Job, Application # Add Application here

admin.site.register(Job)
admin.site.register(Application) # Add this line