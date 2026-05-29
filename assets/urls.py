from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_asset, name='add_asset'),
    path('edit/<int:id>/', views.edit_asset, name='edit_asset'),
    path('delete/<int:id>/', views.delete_asset, name='delete_asset'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
]