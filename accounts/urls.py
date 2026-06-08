from django.urls import path

from .views import RegisterView, CustomLoginView,HomeView,CustomLogoutView,ProfileView


urlpatterns = [
    path(
        "register/",
        RegisterView.as_view(),
        name="register"
    ),

    path(
        "login/",
        CustomLoginView.as_view(),
        name="login"
    ),
    path(
    "",
    HomeView.as_view(),
    name="home"
),
    path(
    "logout/",
    CustomLogoutView.as_view(),
    name="logout"
),
path(
    "profile/",
    ProfileView.as_view(),
    name="profile"
),
]