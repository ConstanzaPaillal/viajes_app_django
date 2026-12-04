from django import forms
from django.contrib.auth.hashers import make_password

from . import models as mo

SELECT_VACIO = '-- Selecciona una opción --'


def fecha():
    # format='%Y-%m-%d' hace que al editar la fecha aparezca cargada en el input
    return forms.DateInput(format='%Y-%m-%d', attrs={'type': 'date'})


class BaseForm(forms.ModelForm):
    """Pone el texto vacío de los select y las clases de Bootstrap en todos los forms."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            if isinstance(campo, forms.ModelChoiceField):
                campo.empty_label = SELECT_VACIO
            if isinstance(campo.widget, forms.Select):
                css = 'form-select'
            elif isinstance(campo.widget, forms.CheckboxInput):
                css = 'form-check-input'
            else:
                css = 'form-control'
            campo.widget.attrs['class'] = (campo.widget.attrs.get('class', '') + ' ' + css).strip()


class PaisForm(BaseForm):
    class Meta:
        model = mo.Pais
        fields = ['nombre', 'nacionalidad', 'iso_2', 'iso_3']
        widgets = {
            'nombre': forms.TextInput(attrs={'placeholder': 'Nombre del país...'}),
            'nacionalidad': forms.TextInput(attrs={'placeholder': 'Nacionalidad...'}),
            'iso_2': forms.TextInput(attrs={'placeholder': 'Código ISO de 2 letras...'}),
            'iso_3': forms.TextInput(attrs={'placeholder': 'Código ISO de 3 letras...'}),
        }


class RegionForm(BaseForm):
    class Meta:
        model = mo.Region
        fields = ['codigo', 'region']
        widgets = {
            'codigo': forms.TextInput(attrs={'placeholder': 'Código de la región...'}),
            'region': forms.TextInput(attrs={'placeholder': 'Nombre de la región...'}),
        }


class ProvinciaForm(BaseForm):
    class Meta:
        model = mo.Provincia
        fields = ['codigo', 'provincia', 'region']
        widgets = {
            'codigo': forms.TextInput(attrs={'placeholder': 'Código de la provincia...'}),
            'provincia': forms.TextInput(attrs={'placeholder': 'Nombre de la provincia...'}),
            'region': forms.Select(),
        }


class ComunaForm(BaseForm):
    class Meta:
        model = mo.Comuna
        fields = ['codigo', 'comuna', 'provincia']
        widgets = {
            'codigo': forms.TextInput(attrs={'placeholder': 'Código de la comuna...'}),
            'comuna': forms.TextInput(attrs={'placeholder': 'Nombre de la comuna...'}),
            'provincia': forms.Select(),
        }


class DireccionForm(BaseForm):
    class Meta:
        model = mo.Direccion
        fields = ['comuna', 'calle', 'numero', 'departamento']
        widgets = {
            'comuna': forms.Select(),
            'calle': forms.TextInput(attrs={'placeholder': 'Calle...'}),
            'numero': forms.TextInput(attrs={'placeholder': 'Número...'}),
            'departamento': forms.TextInput(attrs={'placeholder': 'Departamento (opcional)...'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # En el modelo estos campos aceptan null, así que no deben ser obligatorios
        for nombre in ('calle', 'numero', 'departamento'):
            self.fields[nombre].required = False


class TipoDestinoForm(BaseForm):
    class Meta:
        model = mo.TipoDestino
        fields = ['tipo', 'descripcion']
        widgets = {
            'tipo': forms.TextInput(attrs={'placeholder': 'Tipo de destino...'}),
            'descripcion': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Descripción (opcional)...'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['descripcion'].required = False


class DestinoForm(BaseForm):
    class Meta:
        model = mo.Destino
        # 'pais' es obligatorio en el modelo (null=False): sin él el guardado falla
        fields = ['nombre', 'descripcion', 'tipo_destino', 'pais', 'direccion', 'precio_referencial']
        widgets = {
            'nombre': forms.TextInput(attrs={'placeholder': 'Nombre del destino...'}),
            'descripcion': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Descripción...'}),
            'tipo_destino': forms.Select(),
            'pais': forms.Select(),
            'direccion': forms.Select(),
            'precio_referencial': forms.NumberInput(attrs={'step': '0.01', 'placeholder': 'Precio referencial...'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for nombre in ('descripcion', 'direccion', 'precio_referencial'):
            self.fields[nombre].required = False


class UsuarioForm(BaseForm):
    class Meta:
        model = mo.Usuario
        fields = ['nombre', 'rut', 'correo', 'telefono', 'nacionalidad',
                  'fecha_nacimiento', 'contrasenia', 'direccion']
        widgets = {
            'nombre': forms.TextInput(attrs={'placeholder': 'Nombre de usuario...'}),
            'rut': forms.TextInput(attrs={'placeholder': 'RUT...'}),
            'correo': forms.EmailInput(attrs={'placeholder': 'Correo electrónico...'}),
            'telefono': forms.TextInput(attrs={'placeholder': 'Teléfono...'}),
            'nacionalidad': forms.Select(),
            'fecha_nacimiento': fecha(),
            'contrasenia': forms.PasswordInput(attrs={'placeholder': 'Contraseña...'}),
            'direccion': forms.Select(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for nombre in ('correo', 'telefono', 'nacionalidad', 'contrasenia', 'direccion'):
            self.fields[nombre].required = False

    def save(self, commit=True):
        usuario = super().save(commit=False)
        nueva = self.cleaned_data.get('contrasenia')
        if nueva:
            # Se guarda con hash, no en texto plano
            usuario.contrasenia = make_password(nueva)
        elif self.instance.pk:
            # Al editar, si se deja vacía se conserva la contraseña actual
            usuario.contrasenia = mo.Usuario.objects.get(pk=self.instance.pk).contrasenia
        if commit:
            usuario.save()
        return usuario


class ItinerarioForm(BaseForm):
    class Meta:
        model = mo.Itinerario
        fields = ['titulo', 'usuario', 'fecha_inicio', 'fecha_fin']
        widgets = {
            'titulo': forms.TextInput(attrs={'placeholder': 'Nombre del itinerario...'}),
            'usuario': forms.Select(),
            'fecha_inicio': fecha(),
            'fecha_fin': fecha(),
        }


class ItinerarioDestinoForm(BaseForm):
    class Meta:
        model = mo.ItinerarioDestino
        fields = ['itinerario', 'destino', 'orden', 'fecha_visita']
        widgets = {
            'itinerario': forms.Select(),
            'destino': forms.Select(),
            'orden': forms.NumberInput(attrs={'min': 1}),
            'fecha_visita': fecha(),
        }


class EstadoReservaForm(BaseForm):
    class Meta:
        model = mo.EstadoReserva
        # El modelo tiene 'estado' (obligatorio) y 'descripcion'; antes solo estaba descripcion
        fields = ['estado', 'descripcion']
        widgets = {
            'estado': forms.TextInput(attrs={'placeholder': 'Estado (pendiente, confirmada...)'}),
            'descripcion': forms.TextInput(attrs={'placeholder': 'Descripción (opcional)...'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['descripcion'].required = False


class ReservaForm(BaseForm):
    class Meta:
        model = mo.Reserva
        fields = ['usuario', 'destino', 'estado', 'fecha_entrada', 'fecha_salida']
        widgets = {
            'usuario': forms.Select(),
            'destino': forms.Select(),
            'estado': forms.Select(),
            'fecha_entrada': fecha(),
            'fecha_salida': fecha(),
        }


class FavoritoForm(BaseForm):
    class Meta:
        model = mo.Favorito
        fields = ['usuario', 'destino']
        widgets = {
            'usuario': forms.Select(),
            'destino': forms.Select(),
        }