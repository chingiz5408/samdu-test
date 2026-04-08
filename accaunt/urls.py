from django.urls import path
from .views import dashboard, profile_view,tests_view

app_name = 'accaunt'

urlpatterns = [
    path("", dashboard, name="dashboard"),
    path("profile/", profile_view, name="profile"),
    path("tests/",tests_view,name="testlar")
]