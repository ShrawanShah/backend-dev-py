from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_url, name='create_url'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('<str:code>/', views.redirect_url, name='redirect'),
]
