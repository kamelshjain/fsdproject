from django.shortcuts import render ,redirect
from django.contrib.auth.decorators import login_required
from allauth.account.views import LoginView, SignupView
from allauth.socialaccount.providers.google.views import OAuth2LoginView
from django.http import HttpResponse

from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from .forms import SignupForm
# Create your views here.
def home(request):
    return render(request,"home.html")
# Create your views here.
def about(request):
    return render(request,"about.html")


def project(request):
    return render(request,"project.html")

def contact(request):
    return render(request,"contact.html")

def glims(request):
    return render(request,"glims.html")
def signup(request):
    return render(request,"signup.html")


# View for handling the signup process
def custom_signup(request):
    # If the user is already authenticated, redirect them to the home page or dashboard
    if request.user.is_authenticated:
        return redirect('home')  # Or wherever you want the user to go after signup
    return render(request, 'signup.html')

# View for handling the login process
def custom_login(request):
    # If the user is already authenticated, redirect them to the home page or dashboard
    if request.user.is_authenticated:
        return redirect('home')  # Or wherever you want the user to go after login
    return render(request, 'login.html')

# This view will redirect the user to the Google OAuth login page
def google_login(request):
    # Redirect to Google login via Allauth
    return redirect('socialaccount_login', provider='google')

# You can also use the built-in login and signup views from django-allauth
# If you'd prefer to use these instead of custom views, you can do so:

# Example for LoginView (Django-allauth built-in view)
class CustomLoginView(LoginView):
    template_name = 'login.html'

# Example for SignupView (Django-allauth built-in view)
class CustomSignupView(SignupView):
    template_name = 'signup.html'

# Optional: Handle callback after Google OAuth authentication
def google_callback(request):
    if request.user.is_authenticated:
        return redirect('home')
    return HttpResponse("Google Authentication Failed.")
from .forms import SignupForm

def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            login(request, user)
            return redirect('home')
    else:
        form = SignupForm()
    return render(request, 'accounts/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')  # A simple template for the home page
