from django.contrib import admin
from .models import Contacto, Evento, Lugar
# Register your models here.
admin.site.register(Evento)
admin.site.register(Lugar)
admin.site.register(Contacto)