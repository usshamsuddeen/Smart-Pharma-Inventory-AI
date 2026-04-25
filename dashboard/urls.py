from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('', views.index, name='index'),
    path('sales/', views.sales, name='sales'),
    path('supplychain/', views.supplychain, name='supplychain'),
    path('inventry/', views.inventry, name='inventry'),
    path('profile/', views.profile, name='profile'),
    path('settings/', views.settings, name='settings'),
]