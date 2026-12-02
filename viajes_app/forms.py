from django import forms
from . import models as mo

class ComunaForm(forms.ModelForm):
    class Meta:
        model = mo.Comuna
        fields = ['comuna', 'provincia']
        widgets = {
            'comuna': forms.TextInput(attrs={'placeholder': 'Nombre de la comuna...', 'type': 'text'}),
            'provincia': forms.Select()
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'provincia' in self.fields:
            self.fields['provincia'].empty_label = '-- Selecciona una opción --'


class DestinoForm(forms.ModelForm):
    class Meta:
        model = mo.Destino
        fields = ['nombre', 'descripcion', 'tipo_destino', 'direccion']
        widgets = {
            'nombre': forms.TextInput(attrs={'placeholder': 'Nombre del destino...', 'type': 'text'}),
            'descripcion': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Descripción...'}),
            'tipo_destino': forms.Select(),
            'direccion': forms.Select()
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'tipo_destino' in self.fields:
            self.fields['tipo_destino'].empty_label = '-- Selecciona una opción --'
        if 'direccion' in self.fields:
            self.fields['direccion'].empty_label = '-- Selecciona una opción --'


class DireccionForm(forms.ModelForm):
    class Meta:
        model = mo.Direccion
        fields = ['calle', 'numero', 'comuna',]
        widgets = {
            'calle': forms.TextInput(attrs={'placeholder': 'Calle...', 'type': 'text'}),
            'numero': forms.TextInput(attrs={'placeholder': 'Número...', 'type': 'text'}),
            'comuna': forms.Select()
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'comuna' in self.fields:
            self.fields['comuna'].empty_label = '-- Selecciona una opción --'


class EstadoReservaForm(forms.ModelForm):
    class Meta:
        model = mo.EstadoReserva
        fields = ['descripcion']
        widgets = {
            'descripcion': forms.TextInput(attrs={'placeholder': 'Estado de reserva...', 'type': 'text'})
        }


class FavoritoForm(forms.ModelForm):
    class Meta:
        model = mo.Favorito
        fields = ['usuario', 'destino']
        widgets = {
            'usuario': forms.Select(),
            'destino': forms.Select()
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'usuario' in self.fields:
            self.fields['usuario'].empty_label = '-- Selecciona una opción --'
        if 'destino' in self.fields:
            self.fields['destino'].empty_label = '-- Selecciona una opción --'


class ItinerarioForm(forms.ModelForm):
    class Meta:
        model = mo.Itinerario
        fields = ['titulo', 'usuario']
        widgets = {
            'titulo': forms.TextInput(attrs={'placeholder': 'Nombre del itinerario...', 'type': 'text'}),
            'usuario': forms.Select()
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'usuario' in self.fields:
            self.fields['usuario'].empty_label = '-- Selecciona una opción --'


class ItinerarioDestinoForm(forms.ModelForm):
    class Meta:
        model = mo.ItinerarioDestino
        fields = ['itinerario', 'destino', 'orden']
        widgets = {
            'itinerario': forms.Select(),
            'destino': forms.Select(),
            'orden': forms.NumberInput(attrs={'type': 'number'})
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'itinerario' in self.fields:
            self.fields['itinerario'].empty_label = '-- Selecciona una opción --'
        if 'destino' in self.fields:
            self.fields['destino'].empty_label = '-- Selecciona una opción --'


class PaisForm(forms.ModelForm):
    class Meta:
        model = mo.Pais
        fields = ['nombre']
        widgets = {
            'nombre': forms.TextInput(attrs={'placeholder': 'Nombre del país...', 'type': 'text'})
        }


class ProvinciaForm(forms.ModelForm):
    class Meta:
        model = mo.Provincia
        fields = ['provincia', 'region']
        widgets = {
            'provincia': forms.TextInput(attrs={'placeholder': 'Nombre de la provincia...', 'type': 'text'}),
            'region': forms.Select()
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'region' in self.fields:
            self.fields['region'].empty_label = '-- Selecciona una opción --'


class RegionForm(forms.ModelForm):
    class Meta:
        model = mo.Region
        fields = ['region',]
        widgets = {
            'region': forms.TextInput(attrs={'placeholder': 'Nombre de la región...', 'type': 'text'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'pais' in self.fields:
            self.fields['pais'].empty_label = '-- Selecciona una opción --'



class ReservaForm(forms.ModelForm):
    class Meta:
        model = mo.Reserva
        fields = ['usuario', 'destino', 'estado']
        widgets = {
            'usuario': forms.Select(),
            'destino': forms.Select(),
            'estado': forms.Select()
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'usuario' in self.fields:
            self.fields['usuario'].empty_label = '-- Selecciona una opción --'
        if 'destino' in self.fields:
            self.fields['destino'].empty_label = '-- Selecciona una opción --'
        if 'estado' in self.fields:
            self.fields['estado'].empty_label = '-- Selecciona una opción --'


class TipoDestinoForm(forms.ModelForm):
    class Meta:
        model = mo.TipoDestino
        fields = ['tipo']
        widgets = {
            'tipo': forms.TextInput(attrs={'placeholder': 'Tipo de destino...', 'type': 'text'})
        }


class UsuarioForm(forms.ModelForm):
    class Meta:
        model = mo.Usuario
        fields = ['nombre', 'correo', 'contrasenia']
        widgets = {
            'nombre': forms.TextInput(attrs={'placeholder': 'Nombre de usuario...', 'type': 'text'}),
            'correo': forms.EmailInput(attrs={'placeholder': 'Correo electrónico...', 'type': 'email'}),
            'contrasenia': forms.PasswordInput(attrs={'placeholder': 'Contraseña...'})
        }