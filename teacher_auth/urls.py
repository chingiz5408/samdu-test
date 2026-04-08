from django.urls import path

from .views import login_success_view, login_view, logout_view

app_name = "teacher_auth"

urlpatterns = [
    path("login/", login_view, name="login"),
    path("login/success/", login_success_view, name="login_success"),
    path("logout/", logout_view, name="logout"),
]