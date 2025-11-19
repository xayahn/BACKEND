from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("user_list/", views.user_list_view, name="user_list"),
    path("", views.home, name="home_html"),
]