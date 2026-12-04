from django.shortcuts import render
from django.urls import reverse_lazy
from rest_framework import viewsets
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from . import models as mo
from . import serializers as ser
from . import forms as fo

# Los success_url usan reverse_lazy con los name= definidos en urls.py:
#   pais_lista, region_lista, provincia_lista, comuna_lista, direccion_lista,
#   tipodestino_lista, destino_lista, usuario_lista, itinerario_lista,
#   itinerariodestino_lista, estadoreserva_lista, reserva_lista, favorito_lista


def vista(request):
    # Revisa que esta plantilla exista en <app>/templates/viajes_core/vista.html
    return render(request, "viajes_core/vista.html")


# ---------- País ----------
class PaisViewSet(viewsets.ModelViewSet):
    queryset = mo.Pais.objects.all()
    serializer_class = ser.PaisSerializer

class PaisListView(ListView):
    model = mo.Pais
    template_name = 'viajes_app/pais/lista.html'


# ---------- Región ----------
class RegionViewSet(viewsets.ModelViewSet):
    queryset = mo.Region.objects.all()
    serializer_class = ser.RegionSerializer

class RegionListView(ListView):
    model = mo.Region
    template_name = 'viajes_app/region/lista.html'


# ---------- Provincia ----------
class ProvinciaViewSet(viewsets.ModelViewSet):
    queryset = mo.Provincia.objects.all()
    serializer_class = ser.ProvinciaSerializer

class ProvinciaListView(ListView):
    model = mo.Provincia
    template_name = 'viajes_app/provincia/lista.html'


# ---------- Comuna ----------
class ComunaViewSet(viewsets.ModelViewSet):
    queryset = mo.Comuna.objects.all()
    serializer_class = ser.ComunaSerializer

class ComunaListView(ListView):
    model = mo.Comuna
    template_name = 'viajes_app/comuna/lista.html'


# ---------- Dirección ----------
class DireccionViewSet(viewsets.ModelViewSet):
    queryset = mo.Direccion.objects.all()
    serializer_class = ser.DireccionSerializer

class DireccionListView(ListView):
    model = mo.Direccion
    template_name = 'viajes_app/direccion/lista.html'


# ---------- Tipo de destino ----------
class TipoDestinoViewSet(viewsets.ModelViewSet):
    queryset = mo.TipoDestino.objects.all()
    serializer_class = ser.TipoDestinoSerializer

class TipoDestinoListView(ListView):
    model = mo.TipoDestino
    template_name = 'viajes_app/tipo_destino/lista.html'

class CrearTipoDestino(CreateView):
    form_class = fo.TipoDestinoForm
    model = mo.TipoDestino
    success_url = reverse_lazy('tipodestino_lista')
    template_name = 'viajes_app/tipo_destino/crear.html'

class EditarTipoDestino(UpdateView):
    model = mo.TipoDestino
    form_class = fo.TipoDestinoForm
    template_name = 'viajes_app/tipo_destino/editar.html'
    success_url = reverse_lazy('tipodestino_lista')

class EliminarTipoDestino(DeleteView):
    model = mo.TipoDestino
    success_url = reverse_lazy('tipodestino_lista')
    template_name = 'viajes_app/tipo_destino/eliminar_tipo_destino.html'

class DetalleTipoDestino(DetailView):
    model = mo.TipoDestino
    template_name = 'viajes_app/tipo_destino/detalle.html'


# ---------- Destino ----------
class DestinoViewSet(viewsets.ModelViewSet):
    queryset = mo.Destino.objects.all()
    serializer_class = ser.DestinoSerializer

class DestinoListView(ListView):
    model = mo.Destino
    template_name = 'viajes_app/destino/lista.html'

class DetalleDestino(DetailView):
    model = mo.Destino
    template_name = 'viajes_app/destino/detalle.html'

class CrearDestino(CreateView):
    form_class = fo.DestinoForm
    model = mo.Destino
    success_url = reverse_lazy('destino_lista')
    template_name = 'viajes_app/destino/crear.html'

class EditarDestino(UpdateView):
    model = mo.Destino
    form_class = fo.DestinoForm
    template_name = 'viajes_app/destino/editar.html'
    success_url = reverse_lazy('destino_lista')

class EliminarDestino(DeleteView):
    model = mo.Destino
    success_url = reverse_lazy('destino_lista')
    template_name = 'viajes_app/destino/eliminar_destino.html'


# ---------- Usuario ----------
class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = mo.Usuario.objects.all()
    serializer_class = ser.UsuarioSerializer

class UsuarioListView(ListView):
    model = mo.Usuario
    template_name = 'viajes_app/usuario/lista.html'

class CrearUsuario(CreateView):
    form_class = fo.UsuarioForm
    model = mo.Usuario
    success_url = reverse_lazy('usuario_lista')
    template_name = 'viajes_app/usuario/crear.html'

class EditarUsuario(UpdateView):
    model = mo.Usuario
    form_class = fo.UsuarioForm
    template_name = 'viajes_app/usuario/editar.html'
    success_url = reverse_lazy('usuario_lista')

class EliminarUsuario(DeleteView):
    model = mo.Usuario
    success_url = reverse_lazy('usuario_lista')
    template_name = 'viajes_app/usuario/eliminar_usuario.html'

class DetalleUsuario(DetailView):
    model = mo.Usuario
    template_name = 'viajes_app/usuario/detalle.html'


# ---------- Itinerario ----------
class ItinerarioViewSet(viewsets.ModelViewSet):
    queryset = mo.Itinerario.objects.all()
    serializer_class = ser.ItinerarioSerializer

class ItinerarioListView(ListView):
    model = mo.Itinerario
    template_name = 'viajes_app/itinerario/lista.html'

class CrearItinerario(CreateView):
    form_class = fo.ItinerarioForm
    model = mo.Itinerario
    success_url = reverse_lazy('itinerario_lista')
    template_name = 'viajes_app/itinerario/crear.html'

class EditarItinerario(UpdateView):
    model = mo.Itinerario
    form_class = fo.ItinerarioForm
    template_name = 'viajes_app/itinerario/editar.html'
    success_url = reverse_lazy('itinerario_lista')

class EliminarItinerario(DeleteView):
    model = mo.Itinerario
    success_url = reverse_lazy('itinerario_lista')
    template_name = 'viajes_app/itinerario/eliminar_itinerario.html'

class DetalleItinerario(DetailView):
    model = mo.Itinerario
    template_name = 'viajes_app/itinerario/detalle.html'


# ---------- Itinerario - Destino ----------
class ItinerarioDestinoViewSet(viewsets.ModelViewSet):
    queryset = mo.ItinerarioDestino.objects.all()
    serializer_class = ser.ItinerarioDestinoSerializer

class ItinerarioDestinoListView(ListView):
    model = mo.ItinerarioDestino
    template_name = 'viajes_app/itinerario_destino/lista.html'

class CrearItinerarioDestino(CreateView):
    form_class = fo.ItinerarioDestinoForm
    model = mo.ItinerarioDestino
    success_url = reverse_lazy('itinerariodestino_lista')
    template_name = 'viajes_app/itinerario_destino/crear.html'

class EditarItinerarioDestino(UpdateView):
    model = mo.ItinerarioDestino
    form_class = fo.ItinerarioDestinoForm
    template_name = 'viajes_app/itinerario_destino/editar.html'
    success_url = reverse_lazy('itinerariodestino_lista')

class EliminarItinerarioDestino(DeleteView):
    model = mo.ItinerarioDestino
    success_url = reverse_lazy('itinerariodestino_lista')
    template_name = 'viajes_app/itinerario_destino/eliminar_itinerario_destino.html'

class DetalleItinerarioDestino(DetailView):
    model = mo.ItinerarioDestino
    template_name = 'viajes_app/itinerario_destino/detalle.html'

# ---------- Estado de reserva ----------
class EstadoReservaViewSet(viewsets.ModelViewSet):
    queryset = mo.EstadoReserva.objects.all()
    serializer_class = ser.EstadoReservaSerializer

class EstadoReservaListView(ListView):
    model = mo.EstadoReserva
    template_name = 'viajes_app/estado_reserva/lista.html'

class CrearEstadoReserva(CreateView):
    form_class = fo.EstadoReservaForm
    model = mo.EstadoReserva
    success_url = reverse_lazy('estadoreserva_lista')
    template_name = 'viajes_app/estado_reserva/crear.html'

class EditarEstadoReserva(UpdateView):
    model = mo.EstadoReserva
    form_class = fo.EstadoReservaForm
    template_name = 'viajes_app/estado_reserva/editar.html'
    success_url = reverse_lazy('estadoreserva_lista')

class EliminarEstadoReserva(DeleteView):
    model = mo.EstadoReserva
    success_url = reverse_lazy('estadoreserva_lista')
    template_name = 'viajes_app/estado_reserva/eliminar_estado_reserva.html'

class DetalleEstadoReserva(DetailView):
    model = mo.EstadoReserva
    template_name = 'viajes_app/estado_reserva/detalle.html'


# ---------- Reserva ----------
class ReservaViewSet(viewsets.ModelViewSet):
    queryset = mo.Reserva.objects.all()
    serializer_class = ser.ReservaSerializer

class ReservaListView(ListView):
    model = mo.Reserva
    template_name = 'viajes_app/reserva/lista.html'

class CrearReserva(CreateView):
    form_class = fo.ReservaForm
    model = mo.Reserva
    success_url = reverse_lazy('reserva_lista')
    template_name = 'viajes_app/reserva/crear.html'

class EditarReserva(UpdateView):
    model = mo.Reserva
    form_class = fo.ReservaForm
    template_name = 'viajes_app/reserva/editar.html'
    success_url = reverse_lazy('reserva_lista')

class EliminarReserva(DeleteView):
    model = mo.Reserva
    success_url = reverse_lazy('reserva_lista')
    template_name = 'viajes_app/reserva/eliminar_reserva.html'

class DetalleReserva(DetailView):
    model = mo.Reserva
    template_name = 'viajes_app/reserva/detalle.html'

# ---------- Favorito ----------
class FavoritoViewSet(viewsets.ModelViewSet):
    queryset = mo.Favorito.objects.all()
    serializer_class = ser.FavoritoSerializer

class FavoritoListView(ListView):
    model = mo.Favorito
    template_name = 'viajes_app/favorito/lista.html'

class CrearFavorito(CreateView):
    form_class = fo.FavoritoForm
    model = mo.Favorito
    success_url = reverse_lazy('favorito_lista')
    template_name = 'viajes_app/favorito/crear.html'

class EditarFavorito(UpdateView):
    model = mo.Favorito
    form_class = fo.FavoritoForm
    template_name = 'viajes_app/favorito/editar.html'
    success_url = reverse_lazy('favorito_lista')

class EliminarFavorito(DeleteView):
    model = mo.Favorito
    success_url = reverse_lazy('favorito_lista')
    template_name = 'viajes_app/favorito/eliminar_favorito.html'

class DetalleFavorito(DetailView):
    model = mo.Favorito
    template_name = 'viajes_app/favorito/detalle.html'