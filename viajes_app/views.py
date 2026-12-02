from django.shortcuts import render
from django.urls import reverse_lazy
from django import forms
from rest_framework import viewsets
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from . import models as mo
from . import serializers as ser
from . import forms as fo

# Create your views here.

def vista(request):
    return render(request, "viajes_core/vista.html")

class PaisViewSet(viewsets.ModelViewSet):
    queryset = mo.Pais.objects.all()
    serializer_class = ser.PaisSerializer

class PaisListView(ListView):
    model = mo.Pais
    template_name = 'viajes_app/pais/lista.html'

class RegionViewSet(viewsets.ModelViewSet):
    queryset = mo.Region.objects.all()
    serializer_class = ser.RegionSerializer

class RegionListView(ListView):
    model = mo.Region
    template_name = 'viajes_app/region/lista.html'

class ProvinciaViewSet(viewsets.ModelViewSet):
    queryset = mo.Provincia.objects.all()
    serializer_class = ser.ProvinciaSerializer

class ProvinciaListView(ListView):
    model = mo.Provincia
    template_name = 'viajes_app/provincia/lista.html'

class ComunaViewSet(viewsets.ModelViewSet):
    queryset = mo.Comuna.objects.all()
    serializer_class = ser.ComunaSerializer

class ComunaListView(ListView):
    model = mo.Comuna
    template_name = 'viajes_app/comuna/lista.html'

class DireccionViewSet(viewsets.ModelViewSet):
    queryset = mo.Direccion.objects.all()
    serializer_class = ser.DireccionSerializer

class DireccionListView(ListView):
    model = mo.Direccion
    template_name = 'viajes_app/direccion/lista.html'

class TipoDestinoViewSet(viewsets.ModelViewSet):
    queryset = mo.TipoDestino.objects.all()
    serializer_class = ser.TipoDestinoSerializer

class TipoDestinoListView(ListView):
    model = mo.TipoDestino
    template_name = 'viajes_app/tipo_destino/lista.html'

class CrearTipoDestino(CreateView):
    form_class = fo.TipoDestinoForm
    model = mo.TipoDestino
    success_url = 'listado_tipos_destino'
    template_name = 'viajes_app/tipo_destino/crear.html'

class EditarTipoDestino(UpdateView):
    model = mo.TipoDestino
    form_class = fo.TipoDestinoForm
    template_name = 'viajes_app/tipo_destino/editar.html'
    success_url = ('listado_tipos_destino')

class EliminarTipoDestino(DeleteView):
    model = mo.TipoDestino
    success_url = reverse_lazy('listado_tipos_destino')
    template_name = 'viajes_app/tipo_destino/eliminar_tipo_destino.html'

class DestinoViewSet(viewsets.ModelViewSet):
    queryset = mo.Destino.objects.all()
    serializer_class = ser.DestinoSerializer

class DestinoListView(ListView):
    model = mo.Destino
    template_name = 'viajes_app/destino/lista.html'

class CrearDestino(CreateView):
    form_class = fo.DestinoForm
    model = mo.Destino
    success_url = 'listado_destinos'
    template_name = 'viajes_app/destino/crear.html'

class EditarDestino(UpdateView):
    model = mo.Destino
    form_class = fo.DestinoForm
    template_name = 'viajes_app/destino/editar.html'
    success_url = ('listado_destinos')

class EliminarDestino(DeleteView):
    model = mo.Destino
    success_url = reverse_lazy('listado_destinos')
    template_name = 'viajes_app/destino/eliminar_destino.html'

class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = mo.Usuario.objects.all()
    serializer_class = ser.UsuarioSerializer

class UsuarioListView(ListView):
    model = mo.Usuario
    template_name = 'viajes_app/usuario/lista.html'

class CrearUsuario(CreateView):
    form_class = fo.UsuarioForm
    model = mo.Usuario
    success_url = 'listado_usuarios'
    template_name = 'viajes_app/usuario/crear.html'

class EditarUsuario(UpdateView):
    model = mo.Usuario
    form_class = fo.UsuarioForm
    template_name = 'viajes_app/usuario/editar.html'
    success_url = ('listado_usuarios')

class EliminarUsuario(DeleteView):
    model = mo.Usuario
    success_url = reverse_lazy('listado_usuarios')
    template_name = 'viajes_app/usuario/eliminar_usuario.html'

class ItinerarioViewSet(viewsets.ModelViewSet):
    queryset = mo.Itinerario.objects.all()
    serializer_class = ser.ItinerarioSerializer

class ItinerarioListView(ListView):
    model = mo.Itinerario
    template_name = 'viajes_app/itinerario/lista.html'

class CrearItinerario(CreateView):
    form_class = fo.ItinerarioForm
    model = mo.Itinerario
    success_url = 'listado_itinerarios'
    template_name = 'viajes_app/itinerario/crear.html'

class EditarItinerario(UpdateView):
    model = mo.Itinerario
    form_class = fo.ItinerarioForm
    template_name = 'viajes_app/itinerario/editar.html'
    success_url = ('listado_itinerarios')

class EliminarItinerario(DeleteView):
    model = mo.Itinerario
    success_url = reverse_lazy('listado_itinerarios')
    template_name = 'viajes_app/itinerario/eliminar_itinerario.html'

class ItinerarioDestinoViewSet(viewsets.ModelViewSet):
    queryset = mo.ItinerarioDestino.objects.all()
    serializer_class = ser.ItinerarioDestinoSerializer  

class ItinerarioDestinoListView(ListView):
    model = mo.ItinerarioDestino
    template_name = 'viajes_app/itinerario_destino/lista.html'

class CrearItinerarioDestino(CreateView):
    form_class = fo.ItinerarioDestinoForm
    model = mo.ItinerarioDestino
    success_url = 'listado_itinerarios_destino'
    template_name = 'viajes_app/itinerario_destino/crear.html'

class EditarItinerarioDestino(UpdateView):
    model = mo.ItinerarioDestino
    form_class = fo.ItinerarioDestinoForm
    template_name = 'viajes_app/itinerario_destino/editar.html'
    success_url = ('listado_itinerarios_destino')

class EliminarItinerarioDestino(DeleteView):
    model = mo.ItinerarioDestino
    success_url = reverse_lazy('listado_itinerarios_destino')
    template_name = 'viajes_app/itinerario_destino/eliminar_itinerario_destino.html'

class EstadoReservaViewSet(viewsets.ModelViewSet):
    queryset = mo.EstadoReserva.objects.all()
    serializer_class = ser.EstadoReservaSerializer

class EstadoReservaListView(ListView):
    model = mo.EstadoReserva
    template_name = 'viajes_app/estado_reserva/lista.html'

class CrearEstadoReserva(CreateView):
    form_class = fo.EstadoReservaForm
    model = mo.EstadoReserva
    success_url = 'listado_estados_reserva'
    template_name = 'viajes_app/estado_reserva/crear.html'

class EditarEstadoReserva(UpdateView):
    model = mo.EstadoReserva
    form_class = fo.EstadoReservaForm
    template_name = 'viajes_app/estado_reserva/editar.html'
    success_url = ('listado_estados_reserva')

class EliminarEstadoReserva(DeleteView):
    model = mo.EstadoReserva
    success_url = reverse_lazy('listado_estados_reserva')
    template_name = 'viajes_app/estado_reserva/eliminar_estado_reserva.html'

class ReservaViewSet(viewsets.ModelViewSet):
    queryset = mo.Reserva.objects.all()
    serializer_class = ser.ReservaSerializer

class ReservaListView(ListView):
    model = mo.Reserva
    template_name = 'viajes_app/reserva/lista.html'

class CrearReserva(CreateView):
    form_class = fo.ReservaForm
    model = mo.Reserva
    success_url = 'listado_reservas'
    template_name = 'viajes_app/reserva/crear.html'

class EditarReserva(UpdateView):
    model = mo.Reserva
    form_class = fo.ReservaForm
    template_name = 'viajes_app/reserva/editar.html'
    success_url = ('listado_reservas')

class EliminarReserva(DeleteView):
    model = mo.Reserva
    success_url = reverse_lazy('listado_reservas')
    template_name = 'viajes_app/reserva/eliminar_reserva.html'  

class FavoritoViewSet(viewsets.ModelViewSet):
    queryset = mo.Favorito.objects.all()
    serializer_class = ser.FavoritoSerializer

class FavoritoListView(ListView):
    model = mo.Favorito
    template_name = 'viajes_app/favorito/lista.html'

class CrearFavorito(CreateView):
    form_class = fo.FavoritoForm
    model = mo.Favorito
    success_url = 'listado_favoritos'
    template_name = 'viajes_app/favorito/crear.html'

class EditarFavorito(UpdateView):
    model = mo.Favorito
    form_class = fo.FavoritoForm
    template_name = 'viajes_app/favorito/editar.html'
    success_url = ('listado_favoritos')

class EliminarFavorito(DeleteView):
    model = mo.Favorito
    success_url = reverse_lazy('listado_favoritos')
    template_name = 'viajes_app/favorito/eliminar_favorito.html'