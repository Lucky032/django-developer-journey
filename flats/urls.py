
from django.urls import path
from . import views

urlpatterns = [
    path('', views.show_message),
    path('show/', views.show_flats),
]