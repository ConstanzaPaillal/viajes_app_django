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
    path('paises/', listas.PaisListView.as_view(), name='pais_lista'),
    path('regiones/', listas.RegionListView.as_view(), name='region_lista'),
    path('provincias/', listas.ProvinciaListView.as_view(), name='provincia_lista'),
    path('comunas/', listas.ComunaListView.as_view(), name='comuna_lista'),
    path('direcciones/', listas.DireccionListView.as_view(), name='direccion_lista'),
    path('tipos-destino/', listas.TipoDestinoListView.as_view(), name='tipodestino_lista'),
    path('tipos-destino/<int:pk>/editar/', views.EditarTipoDestino.as_view(), name='editar_tipo_destino'),
    path('tipos-destino/crear/', views.CrearTipoDestino.as_view(), name='crear_tipo_destino'),
    path('tipos-destino/<int:pk>/eliminar/', views.EliminarTipoDestino.as_view(), name='eliminar_tipo_destino'),
    path('destinos/', listas.DestinoListView.as_view(), name='destino_lista'),
    path('destinos/<int:pk>/editar/', views.EditarDestino.as_view(), name='editar_destino'),
    path('destinos/<int:pk>/eliminar/', views.EliminarDestino.as_view(), name='eliminar_destino'),
    path('destinos/crear/', views.CrearDestino.as_view(), name='crear_destino'),
    path('usuarios/', listas.UsuarioListView.as_view(), name='usuario_lista'),
    path('usuarios/<int:pk>/editar/', views.EditarUsuario.as_view(), name='editar_usuario'),
    path('usuarios/<int:pk>/eliminar/', views.EliminarUsuario.as_view(), name='eliminar_usuario'),
    path('usuarios/crear/', views.CrearUsuario.as_view(), name='crear_usuario'),
    path('itinerarios/', listas.ItinerarioListView.as_view(), name='itinerario_lista'),
    path('itinerarios/<int:pk>/editar/', views.EditarItinerario.as_view(), name='editar_itinerario'),
    path('itinerarios/<int:pk>/eliminar/', views.EliminarItinerario.as_view(), name='eliminar_itinerario'),
    path('itinerarios/crear/', views.CrearItinerario.as_view(), name='crear_itinerario'),
    path('itinerarios-destinos/', listas.ItinerarioDestinoListView.as_view(), name='itinerariodestino_lista'),
    path('itinerarios-destinos/<int:pk>/editar/', views.EditarItinerarioDestino.as_view(), name='editar_itinerariodestino'),
    path('itinerarios-destinos/<int:pk>/eliminar/', views.EliminarItinerarioDestino.as_view(), name='eliminar_itinerariodestino'),
    path('itinerarios-destinos/crear/', views.CrearItinerarioDestino.as_view(), name='crear_itinerariodestino'),
    path('estados-reserva/', listas.EstadoReservaListView.as_view(), name='estadoreserva_lista'),
    path('estados-reserva/<int:pk>/editar/', views.EditarEstadoReserva.as_view(), name='editar_estadoreserva'),
    path('estados-reserva/<int:pk>/eliminar/', views.EliminarEstadoReserva.as_view(), name='eliminar_estadoreserva'),
    path('estados-reserva/crear/', views.CrearEstadoReserva.as_view(), name='crear_estadoreserva'),
    path('reservas/', listas.ReservaListView.as_view(), name='reserva_lista'),
    path('reservas/<int:pk>/editar/', views.EditarReserva.as_view(), name='editar_reserva'),
    path('reservas/<int:pk>/eliminar/', views.EliminarReserva.as_view(), name='eliminar_reserva'),
    path('reservas/crear/', views.CrearReserva.as_view(), name='crear_reserva'),
    path('favoritos/', listas.FavoritoListView.as_view(), name='favorito_lista'),
    path('favoritos/<int:pk>/editar/', views.EditarFavorito.as_view(), name='editar_favorito'),
    path('favoritos/<int:pk>/eliminar/', views.EliminarFavorito.as_view(), name='eliminar_favorito'),
    path('favoritos/crear/', views.CrearFavorito.as_view(), name='crear_favorito'),
    path('api/', include(router.urls)),
]

