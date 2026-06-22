from django.urls import path
from . import views


urlpatterns = [
    path("register/", views.RegisterUser, name="register"),
    path("login-user/", views.AuthenticateUser, name="login-user"),
    path("profile/<str:uuid>", views.GetProfileData, name="user-profile-info"),
    path("login-admin/", views.AuthenticateAdmin, name="login-admin"),
    path("logout/", views.LogOut, name="logout"),
]
