from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('Register/', views.register_view, name="Register"),
    path('dashboard/', views.dashboard_view, name="dashboard"),
    path('logout/', views.logout_view, name='logout'),

]
