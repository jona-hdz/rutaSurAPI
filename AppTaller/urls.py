from django.urls import path
from AppTaller import views as taller

urlpatterns = [
    path('clientes/', taller.ClienteLista.as_view(), name='cliente-lista'),
    path('clientes/<int:pk>/', taller.ClienteDetalle.as_view(), name='cliente-detalle'),
    path('categorias/', taller.CategoriaLista.as_view(), name='categoria-lista'),
    path('categorias/<int:pk>/', taller.CategoriaDetalle.as_view(), name='categoria-detalle'),
    path('vehiculos/', taller.VehiculoLista.as_view(), name='vehiculo-lista'),
    path('vehiculos/<int:pk>/', taller.VehiculoDetalle.as_view(), name='vehiculo-detalle'),
    path('ordenes/', taller.OrdenLista.as_view(), name='orden-lista'),
    path('ordenes/<int:pk>/', taller.OrdenDetalle.as_view(), name='orden-detalle'),
]