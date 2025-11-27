from django.urls import path
from . import views

urlpatterns = [
    # Ruta de la página principal
    
    path('', views.lista_computadoras, name = 'lista_computadoras'),

    # Ruta para agregar
    
    path('agregar/', views.agregar_computadora, name = 'agregar_computadora'),

    # Ruta para editar
    
    path('editar/<int:id>/', views.editar_computadora, name = 'editar_computadora'),

    # Ruta para borrar
    path('borrar/<int:id>/', views.borrar_computadora, name = 'borrar_computadora'),
]