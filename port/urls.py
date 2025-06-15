
from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView
urlpatterns = [
    path("",views.home,name="home"),
    path("about/",views.about,name="about"),
    path("project/",views.project,name="project"),

    path("contact/",views.contact,name="contact"),
    path("glims/",views.glims,name="glims"),
    path("signup/",views.signup,name="signup"),
      # Make sure this is included
    
    path('accounts/login/', views.custom_login, name='custom_login'),  # Custom login view
    path('accounts/signup/', views.custom_signup, name='custom_signup'),  # Custom signup view
    path('accounts/google/login/', views.google_login, name='google_login'),  # Google login redirect
    path('accounts/google/login/callback/', views.google_callback, name='google_callback'),  # Google callback URL

    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),

    path('home/', views.home, name='home'),  # Add the home page URL

path('logout/', LogoutView.as_view(next_page='/'), name='logout'),

]
