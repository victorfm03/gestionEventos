from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_eventos, name='lista_eventos'),
    path('evento/nuevo', views.nuevoevento, name="nuevoevento"),
    path('contacto', views.contacto, name="contacto"),
    path('eventos/editar/<int:pk>', views.editar_evento, name="editar_evento"),
]