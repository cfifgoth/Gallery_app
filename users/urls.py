from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from django.views.generic import CreateView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


app_name = "users"

urlpatterns = [
    path(
        "login/",
        LoginView.as_view(
            template_name="users/login.html", redirect_authenticated_user=True
        ),
        name="login",
    ),
    path("logout/", LogoutView.as_view(next_page="login"), name="logout"),
    path(
        "register/",
        CreateView.as_view(
            model=User,
            form_class=UserCreationForm,
            template_name="users/register.html",
            success_url="/images/",
        ),
        name="register",
    ),
]
