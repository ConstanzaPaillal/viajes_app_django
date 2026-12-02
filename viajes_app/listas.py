from django.views.generic import ListView

from .models import (
    Pais, Region, Provincia, Comuna, Direccion, TipoDestino, Destino, Usuario, Itinerario, ItinerarioDestino, EstadoReserva, Reserva, Favorito,
)

# Botones de navegación que se muestran sobre cada tabla: (nombre de la URL, texto)
MENU = [
    ('pais_lista', 'Países'),
    ('region_lista', 'Regiones'),
    ('provincia_lista', 'Provincias'),
    ('comuna_lista', 'Comunas'),
    ('direccion_lista', 'Direcciones'),
    ('tipodestino_lista', 'Tipos de destino'),
    ('destino_lista', 'Destinos'),
    ('usuario_lista', 'Usuarios'),
    ('itinerario_lista', 'Itinerarios'),
    ('itinerariodestino_lista', 'Destinos por itinerario'),
    ('estadoreserva_lista', 'Estados de reserva'),
    ('reserva_lista', 'Reservas'),
    ('favorito_lista', 'Favoritos'),
]


class ListaBaseView(ListView):
    """Comportamiento común de todos los listados: paginación y datos para el menú."""
    paginate_by = 15
    titulo = ''
    nombre_url = ''
    url_api = ''

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto['titulo'] = self.titulo
        contexto['nombre_url'] = self.nombre_url
        contexto['url_api'] = self.url_api
        contexto['menu'] = MENU
        return contexto


class PaisListView(ListaBaseView):
    queryset = Pais.objects.filter(habilitado=True).order_by('id')
    template_name = 'viajes_app/pais/lista.html'
    context_object_name = 'paises'
    titulo = 'Países'
    nombre_url = 'pais_lista'
    url_api = '/api/paises/'


class RegionListView(ListaBaseView):
    queryset = Region.objects.filter(habilitado=True).order_by('id')
    template_name = 'viajes_app/region/lista.html'
    context_object_name = 'regiones'
    titulo = 'Regiones'
    nombre_url = 'region_lista'
    url_api = '/api/regiones/'


class ProvinciaListView(ListaBaseView):
    queryset = Provincia.objects.filter(habilitado=True).select_related('region').order_by('id')
    template_name = 'viajes_app/provincia/lista.html'
    context_object_name = 'provincias'
    titulo = 'Provincias'
    nombre_url = 'provincia_lista'
    url_api = '/api/provincias/'


class ComunaListView(ListaBaseView):
    queryset = Comuna.objects.filter(habilitado=True).select_related('provincia').order_by('id')
    template_name = 'viajes_app/comuna/lista.html'
    context_object_name = 'comunas'
    titulo = 'Comunas'
    nombre_url = 'comuna_lista'
    url_api = '/api/comunas/'


class DireccionListView(ListaBaseView):
    queryset = Direccion.objects.filter(habilitado=True).select_related('comuna').order_by('id')
    template_name = 'viajes_app/direccion/lista.html'
    context_object_name = 'direcciones'
    titulo = 'Direcciones'
    nombre_url = 'direccion_lista'
    url_api = '/api/direcciones/'


class TipoDestinoListView(ListaBaseView):
    queryset = TipoDestino.objects.filter(habilitado=True).order_by('id')
    template_name = 'viajes_app/tipodestino/lista.html'
    context_object_name = 'tipos_destino'
    titulo = 'Tipos de destino'
    nombre_url = 'tipodestino_lista'
    url_api = '/api/tipos-destino/'


class DestinoListView(ListaBaseView):
    queryset = Destino.objects.filter(habilitado=True).select_related('tipo_destino', 'pais').order_by('id')
    template_name = 'viajes_app/destino/lista.html'
    context_object_name = 'destinos'
    titulo = 'Destinos'
    nombre_url = 'destino_lista'
    url_api = '/api/destinos/'


class UsuarioListView(ListaBaseView):
    queryset = Usuario.objects.filter(habilitado=True).select_related('nacionalidad').order_by('id')
    template_name = 'viajes_app/usuario/lista.html'
    context_object_name = 'usuarios'
    titulo = 'Usuarios'
    nombre_url = 'usuario_lista'
    url_api = '/api/usuarios/'


class ItinerarioListView(ListaBaseView):
    queryset = Itinerario.objects.filter(habilitado=True).select_related('usuario').order_by('id')
    template_name = 'viajes_app/itinerario/lista.html'
    context_object_name = 'itinerarios'
    titulo = 'Itinerarios'
    nombre_url = 'itinerario_lista'
    url_api = '/api/itinerarios/'


class ItinerarioDestinoListView(ListaBaseView):
    queryset = ItinerarioDestino.objects.filter(habilitado=True).select_related('itinerario', 'destino').order_by('id')
    template_name = 'viajes_app/itinerariodestino/lista.html'
    context_object_name = 'itinerarios_destinos'
    titulo = 'Destinos por itinerario'
    nombre_url = 'itinerariodestino_lista'
    url_api = '/api/itinerarios-destinos/'


class EstadoReservaListView(ListaBaseView):
    queryset = EstadoReserva.objects.filter(habilitado=True).order_by('id')
    template_name = 'viajes_app/estadoreserva/lista.html'
    context_object_name = 'estados_reserva'
    titulo = 'Estados de reserva'
    nombre_url = 'estadoreserva_lista'
    url_api = '/api/estados-reserva/'


class ReservaListView(ListaBaseView):
    queryset = Reserva.objects.select_related('usuario', 'destino', 'estado').order_by('id')
    template_name = 'viajes_app/reserva/lista.html'
    context_object_name = 'reservas'
    titulo = 'Reservas'
    nombre_url = 'reserva_lista'
    url_api = '/api/reservas/'


class FavoritoListView(ListaBaseView):
    queryset = Favorito.objects.select_related('usuario', 'destino').order_by('id')
    template_name = 'viajes_app/favorito/lista.html'
    context_object_name = 'favoritos'
    titulo = 'Favoritos'
    nombre_url = 'favorito_lista'
    url_api = '/api/favoritos/'
