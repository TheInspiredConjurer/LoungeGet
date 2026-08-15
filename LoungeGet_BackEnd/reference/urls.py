from django.urls import path
from . import views

urlpatterns = [
    path("countries/", views.GetCountriesList, name="get_country_list"),
    # path(
    #     "password-reset/request/",
    #     views.RequestPasswordReset,
    #     name="password-reset-request",
    # ),
    # path("login-user/", views.AuthenticateUser, name="login-user"),
    # path("profile/me/", views.GetProfileData, name="get-profile-data"),
    # path("profile/<str:uuid>/", views.GetProfileData, name="user-profile-info"),
    # path("profile/<str:uuid>/edit/", views.EditProfileData, name="edit-user-profile"),
    # path("login-admin/", views.AuthenticateAdmin, name="login-admin"),
    # path("logout/", views.LogOut, name="logout"),
    # path("password-reset/", views.PasswordResetView.as_view(), name="password-reset"),
    # path("token-refresh/", views.TokenRefresh, name="token-refresh"),
]
