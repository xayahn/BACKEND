from django.contrib import admin
from .models import UserRegistration

@admin.register(UserRegistration)
class UserRegistrationAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "email", "gender", "date_registered")
    search_fields = ("first_name", "last_name", "email")