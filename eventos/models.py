from django.db import models

# Create your models here.

class Lugar(models.Model):
    nombre = models.CharField(max_length=200, unique=True)
    

    def __str__(self):
        return self.nombre

class Evento(models.Model):
    nombre = models.CharField(max_length=200, unique=True)
    direccion = models.CharField(max_length=100)
    aforo = models.PositiveIntegerField()
    lugar = models.ForeignKey(Lugar, on_delete=models.CASCADE, null=True, blank=True)
    fecha = models.DateField(null=True, blank=True)
    precio = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    def __str__(self):
        return self.nombre

class Contacto(models.Model):
    asunto = models.CharField(max_length=200)
    nombre = models.CharField(max_length=200,null=True, blank=True)
    email = models.EmailField()
    fecha_creacion = models.DateTimeField(null=True, blank=True)
    usuario_creacion = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True, blank=True)
    mensaje = models.TextField()
    telefono = models.CharField(max_length=12)
    def __str__(self):
        return f"{self.asunto} - {self.email}"