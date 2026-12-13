from django.urls import path
from . import views

urlpatterns = [
    path('', views.calcular_cumpleanios, name='calcular_cumpleanios'),
]