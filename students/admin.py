from django.contrib import admin
from .models import Student

# This shows the Student model inside the admin panel
admin.site.register(Student)