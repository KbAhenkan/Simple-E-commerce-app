from django.urls import path
from . import views

urlpatterns =[
    path('', views.home_view, name='home'),
    path('create/', views.create_view, name='create'),
    path('read/', views.read_view, name="read"),
    path('delete/<customer_id>/', views.delete_view, name="delete"),
    path('register/', views.register_view, name="register"),
    path('login/', views.login_view, name="login"),
    path('read/', views.logout_view, name="logout"),
]