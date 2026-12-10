from datetime import timezone

from django.shortcuts import get_object_or_404, redirect, render
from .models import Evento
from .forms import *
from django.contrib import messages

# Create your views here.

def lista_eventos(request):
    eventos = Evento.objects.all().order_by('nombre')

    nombre = request.GET.get('nombre', "")

    if nombre:
        eventos=eventos.filter(nombre__icontains=nombre)

    return render(request, 'eventos/lista_eventos.html', {'eventos': eventos})


def nuevoevento(request):

    if request.method == "POST":
        formulario = EventoForm(request.POST)

        if formulario.is_valid():

            nombre = formulario.cleaned_data["nombre"]
            direccion = formulario.cleaned_data["direccion"]
            aforo = formulario.cleaned_data["aforo"]

            evento=Evento.objects.create(nombre=nombre, direccion=direccion,aforo=aforo)

            messages.success(request, "Evento creado correctamente.")
            return redirect('lista_eventos')
        else:
            messages.error(request, formulario.errors)
        
    formulario = EventoForm()


    return render(request, 'eventos/eventoform.html', {'formulario': formulario})

    # mensaje=""

    # if request.method == "POST":

    #     nombre = request.POST.get("nombre","")
    #     direccion = request.POST.get("direccion","")
    #     aforo = request.POST.get("aforo","")

    #     evento=Evento.objects.create(nombre=nombre, direccion=direccion,aforo=aforo)

    #     mensaje=f"Evento {evento} insertado correctamente en la base de datos"

    #     return redirect('eventos:lista_eventos')
        
    #     evento.save()

    # return render(request,'eventos/nuevo_evento.html',{"mensaje":mensaje})

def contacto(request):

    if request.method == "POST":
        formulario = ContactoForm(request.POST)

        if formulario.is_valid():

            # contacto = formulario.save(commit=False)
            # contacto.usuario_creacion = request.user
            # contacto.fecha_creacion = timezone.now()
            # contacto.save()
            formulario.save()
            messages.success(request, "Mensaje enviado correctamente.")
            return redirect('lista_eventos')
    else:
        formulario = ContactoForm()

    return render(request, 'eventos/contacto.html', {'formulario': formulario})

def editar_evento(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    if request.method == "POST":
        formulario = EventoForm(request.POST, instance=evento)

        if formulario.is_valid():
            formulario.save()
            messages.success(request, "Evento actualizado correctamente.")
            return redirect('lista_eventos')
        else:
            messages.error(request, formulario.errors)
    else:
        formulario = EventoForm(instance=evento)

    return render(request, 'eventos/eventoform.html', {'formulario': formulario, 'action':'edit'})