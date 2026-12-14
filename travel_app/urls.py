from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.travel_list, name='home'),
    path('create/', views.create_travel, name='create_travel'),
    path('travels/', views.travel_list, name='travel_list'),
    path('travels/<int:id>/', views.travel_details, name='travel_details'),
    path('update/<int:id>/', views.update_travel, name='update_travel'),
    path('delete/<int:id>/', views.delete_travel, name='delete_travel'),

    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(
        template_name='travel_app/login.html'
    ), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]