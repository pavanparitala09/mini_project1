from django.urls import path
from . import views

urlpatterns = [
    path('', views.AdminLogin, name='admin_login'),
    path('admin_login_check/', views.AdminLoginCheck, name='admin_login_check'),
    path('register_users/', views.RegisterUsersView, name='register_users'),
    path('activate_users/', views.ActivaUsers, name='activate_users'),
    path('admin_ml/', views.adminML, name='admin_ml'),
]


