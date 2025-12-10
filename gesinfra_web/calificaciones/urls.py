from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_calificaciones, name='listar_calificaciones'),
    path('registrar/', views.registrar_calificacion, name='registrar_calificacion'),
]