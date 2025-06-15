from django.contrib.auth.signals import user_logged_in
from django.dispatch import receiver
from .models import LoginActivity
from django.http import HttpRequest

@receiver(user_logged_in)
def track_user_login(sender, request: HttpRequest, user, **kwargs):
    ip_address = request.META.get('REMOTE_ADDR')  # Optional: Get IP address
    LoginActivity.objects.create(user=user, ip_address=ip_address)
