# admin.py
from django.contrib import admin
from .models import LoginActivity

@admin.register(LoginActivity)
class LoginActivityAdmin(admin.ModelAdmin):
    list_display = ('user', 'login_time', 'ip_address')  # Show relevant fields in the admin
    search_fields = ('user__username', 'ip_address')    # Enable search by username or IP address
