from django.contrib import admin
from django.urls import path

from schedule import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("accounts/login/", views.login_view, name="login"),
    path("accounts/logout/", views.logout_view, name="logout"),
    path("register/", views.register, name="register"),
    path("mainpage/", views.index, name="index"),
]
