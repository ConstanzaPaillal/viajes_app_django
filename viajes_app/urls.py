from django.urls import path, include
from . import views
from rest_framework import routers
from viajes_app import views
from . import listas

router = routers.DefaultRouter() 

router.register(r'paises', views.PaisViewSet)
router.register(r'regiones', views.RegionViewSet)
router.register(r'provincias', views.ProvinciaViewSet)
router.register(r'comunas', views.ComunaViewSet)
router.register(r'direcciones', views.DireccionViewSet)
router.register(r'tipos-destino', views.TipoDestinoViewSet)
router.register(r'destinos', views.DestinoViewSet)
router.register(r'usuarios', views.UsuarioViewSet)
router.register(r'itinerarios', views.ItinerarioViewSet)
router.register(r'itinerarios-destinos', views.ItinerarioDestinoViewSet)
router.register(r'estados-reserva', views.EstadoReservaViewSet)
router.register(r'reservas', views.ReservaViewSet)
router.register(r'favoritos', views.FavoritoViewSet)


urlpatterns = [
    path('', views.vista, name='bienvenida'),
    path('pais/', listas.PaisListView.as_view(), name='pais_lista'),
    path('regione/', listas.RegionListView.as_view(), name='region_lista'),
    path('provincia/', listas.ProvinciaListView.as_view(), name='provincia_lista'),
    path('comuna/', listas.ComunaListView.as_view(), name='comuna_lista'),
    path('direccion/', listas.DireccionListView.as_view(), name='direccion_lista'),
    path('tipo-destino/', listas.TipoDestinoListView.as_view(), name='tipodestino_lista'),
    path('tipo-destino/<int:pk>/editar/', views.EditarTipoDestino.as_view(), name='editar_tipo_destino'),
    path('tipo-destino/crear/', views.CrearTipoDestino.as_view(), name='crear_tipo_destino'),
    path('tipo-destino/<int:pk>/eliminar/', views.EliminarTipoDestino.as_view(), name='eliminar_tipo_destino'),
    path('tipo-destino/<int:pk>/', views.DetalleTipoDestino.as_view(), name='detalle_tipo_destino'),
    path('destino/', listas.DestinoListView.as_view(), name='destino_lista'),
    path('destino/<int:pk>/editar/', views.EditarDestino.as_view(), name='editar_destino'),
    path('destino/<int:pk>/eliminar/', views.EliminarDestino.as_view(), name='eliminar_destino'),
    path('destino/crear/', views.CrearDestino.as_view(), name='crear_destino'),
    path('destino/<int:pk>/', views.DetalleDestino.as_view(), name='detalle_destino'),
    path('usuario/', listas.UsuarioListView.as_view(), name='usuario_lista'),
    path('usuario/<int:pk>/editar/', views.EditarUsuario.as_view(), name='editar_usuario'),
    path('usuario/<int:pk>/eliminar/', views.EliminarUsuario.as_view(), name='eliminar_usuario'),
    path('usuario/crear/', views.CrearUsuario.as_view(), name='crear_usuario'),
    path('usuario/<int:pk>/', views.DetalleUsuario.as_view(), name='detalle_usuario'),
    path('itinerario/', listas.ItinerarioListView.as_view(), name='itinerario_lista'),
    path('itinerario/<int:pk>/editar/', views.EditarItinerario.as_view(), name='editar_itinerario'),
    path('itinerario/<int:pk>/eliminar/', views.EliminarItinerario.as_view(), name='eliminar_itinerario'),
    path('itinerario/crear/', views.CrearItinerario.as_view(), name='crear_itinerario'),
    path('itinerario/<int:pk>/', views.DetalleItinerario.as_view(), name='detalle_itinerario'),
    path('itinerario-destino/', listas.ItinerarioDestinoListView.as_view(), name='itinerariodestino_lista'),
    path('itinerario-destino/<int:pk>/editar/', views.EditarItinerarioDestino.as_view(), name='editar_itinerariodestino'),
    path('itinerario-destino/<int:pk>/eliminar/', views.EliminarItinerarioDestino.as_view(), name='eliminar_itinerariodestino'),
    path('itinerario-destino/crear/', views.CrearItinerarioDestino.as_view(), name='crear_itinerariodestino'),
    path('itinerario-destino/<int:pk>/', views.DetalleItinerarioDestino.as_view(), name='detalle_itinerariodestino'),
    path('estado-reserva/', listas.EstadoReservaListView.as_view(), name='lista_estado_reserva'),
    path('estado-reserva/<int:pk>/editar/', views.EditarEstadoReserva.as_view(), name='editar_estado_reserva'),
    path('estado-reserva/<int:pk>/eliminar/', views.EliminarEstadoReserva.as_view(), name='eliminar_estado_reserva'),
    path('estado-reserva/crear/', views.CrearEstadoReserva.as_view(), name='crear_estado_reserva'),
    path('estado-reserva/<int:pk>/', views.DetalleEstadoReserva.as_view(), name='detalle_estado_reserva'),
    path('reserva/', listas.ReservaListView.as_view(), name='reserva_lista'),
    path('reserva/<int:pk>/editar/', views.EditarReserva.as_view(), name='editar_reserva'),
    path('reserva/<int:pk>/eliminar/', views.EliminarReserva.as_view(), name='eliminar_reserva'),
    path('reserva/crear/', views.CrearReserva.as_view(), name='crear_reserva'),
    path('reserva/<int:pk>/', views.DetalleReserva.as_view(), name='detalle_reserva'),
    path('favorito/', listas.FavoritoListView.as_view(), name='favorito_lista'),
    path('favorito/<int:pk>/editar/', views.EditarFavorito.as_view(), name='editar_favorito'),
    path('favorito/<int:pk>/eliminar/', views.EliminarFavorito.as_view(), name='eliminar_favorito'),
    path('favorito/crear/', views.CrearFavorito.as_view(), name='crear_favorito'),
    path('favorito/<int:pk>/', views.DetalleFavorito.as_view(), name='detalle_favorito'),
    path('api/', include(router.urls)),
]

