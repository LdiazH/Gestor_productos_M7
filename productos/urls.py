from django.urls import path
from .views import *

urlpatterns = [
    path('', index, name='index'),
    path('productos/',ProductoListView.as_view(),name='lista_productos'),
    path('productos/crear/',ProductoCreateView.as_view(),name='crear_producto'),
    path('productos/<int:pk>/',ProductoDetailView.as_view(),name='detalle_producto'),
    path('productos/editar/<int:pk>/',ProductoUpdateView.as_view(),name='editar_producto'),
    path('productos/eliminar/<int:pk>/',ProductoDeleteView.as_view(),name='eliminar_producto'),
    # path('lista/', views.producto_lista, name='producto_lista'),
    path('categorias/', CategoriaListView.as_view(), name='lista_categorias'),
    path('categorias/crear/', CategoriaCreateView.as_view(), name='crear_categoria'),
    path('categorias/<int:pk>/editar/', CategoriaUpdateView.as_view(), name='editar_categoria'),
    path('categorias/<int:pk>/eliminar/', CategoriaDeleteView.as_view(), name='eliminar_categoria'),
    path('etiqueta/', EtiquetaListView.as_view(), name='lista_etiqueta'),
    path('etiqueta/crear/', EtiquetaCreateView.as_view(), name='crear_etiqueta'),
    path('etiqueta/<int:pk>/editar/', EtiquetaUpdateView.as_view(), name='editar_etiqueta'),
    path('etiqueta/<int:pk>/eliminar/', EtiquetaDeleteView.as_view(), name='eliminar_etiqueta'),
    
]