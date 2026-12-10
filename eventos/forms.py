from django import forms

from eventos.models import Contacto, Evento, Lugar

# class EventoForm(forms.Form):
#     nombre = forms.CharField(max_length=200, required=True, label="nombre",widget=forms.TextInput(attrs={"class": "form-control","placeholder": "Nombre del evento"}))
#     direccion = forms.CharField(max_length=100, label="direccion",widget=forms.Textarea(attrs={"class": "form-control","rows":4, "placeholder": "Dirección del evento"}))
#     aforo = forms.IntegerField(min_value=0, max_value=500, label="aforo")
#     fecha = forms.DateField(widget=forms.DateInput(attrs={"type": "date","class": "form-control"}))
#     password = forms.CharField(widget=forms.PasswordInput(attrs={"class": "form-control"}))
#     disponible = forms.BooleanField(required=False, label="Disponible")


#     def clean_aforo(self):
#         aforo = self.cleaned_data["aforo"]

#         if aforo < 50:
#             raise forms.ValidationError("El aforo no debe ser menor de 50")
#         return aforo


#     def clean(self):

#         cleaned_aforo = super().clean()

#         inicio = cleaned_aforo.get("fecha_inicio")
#         fin = cleaned_aforo.get("fecha_fin")

#         if inicio and fin and fin < inicio:

#             self.add_error(
#                 "aforo",
#                 "Debe ser posterior o igual a la fecha de inicio."
#             )

#         return cleaned_aforo

class EventoForm(forms.ModelForm):

    class Meta:
        model = Evento
        fields = '__all__'
        labels = {'direccion': 'Dirección del evento'}
        widgets = {'direccion': forms.Textarea(attrs={"class": "form-control","rows":4}),
                   'fecha': forms.DateInput(attrs={"type": "date"},format='%Y-%m-%d'),
                   }
        # exclude = ['direccion']
    
    def clean_precio(self):

        precio = self.cleaned_data["precio"]

        if precio < 0:

            raise forms.ValidationError(
                "El precio no puede ser negativo."
            )

        return 

class ContactoForm(forms.ModelForm):

    class Meta:
        model = Contacto
        fields = '__all__'
        exclude = ['fecha_creacion', 'usuario_creacion']