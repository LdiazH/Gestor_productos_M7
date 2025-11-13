from django.shortcuts import render,redirect
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView, DetailView
from .models import Producto, Detalle, Categoria, Etiqueta
from .forms import ProductoForm
from django import forms
from django.urls import reverse_lazy
# Create your views here.
def index(request):
    return render(request,'index.html')

class ProductoListView(LoginRequiredMixin, ListView): #listview
    template_name = "productos.html"
    model = Producto
    context_object_name = 'productos'
    
    def get_queryset(self):
        queryset = super().get_queryset()
        buscar = self.request.GET.get('buscar')
        if buscar:
            queryset = queryset.filter(nombre__icontains=buscar)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["buscar"] = self.request.GET.get("buscar", "")
        return context
    
class ProductoCreateView(LoginRequiredMixin, CreateView):
    template_name = 'productos_crear.html'
    model = Producto
    form_class = ProductoForm
    success_url = reverse_lazy('lista_productos')

    def form_valid(self, form):
        response = super().form_valid(form)
        unidades = self.request.POST.get('unidades')
        peso = self.request.POST.get('peso')
        Detalle.objects.create(producto=self.object, unidades=unidades, peso=peso)
        return response
    
class ProductoDetailView(LoginRequiredMixin, DetailView):
    template_name = 'detalle_producto.html'
    model = Producto
    context_object_name = 'producto'
    
class ProductoUpdateView(LoginRequiredMixin, UpdateView, UserPassesTestMixin):
    template_name = 'actualizar_producto.html'
    model = Producto
    form_class = ProductoForm
    success_url = reverse_lazy('lista_productos')

    def form_valid(self, form):
        response = super().form_valid(form)

        # actualizar detalle
        unidades = self.request.POST.get('unidades')
        peso = self.request.POST.get('peso')

        detalle, created = Detalle.objects.get_or_create(producto=self.object)
        detalle.unidades = unidades
        detalle.peso = peso
        detalle.save()
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        detalle = Detalle.objects.filter(producto=self.object).first()
        context["detalle"] = detalle
        return context
    

class ProductoDeleteView(LoginRequiredMixin, DeleteView, UserPassesTestMixin):
    template_name = 'borrar_producto.html'
    model = Producto
    success_url = reverse_lazy('lista_productos')
    
    
# categorias templates

class CategoriaListView(LoginRequiredMixin, ListView):
    template_name = 'categoria_lista.html'
    model = Categoria
    context_object_name = 'categorias'


class CategoriaCreateView(LoginRequiredMixin, CreateView):
    template_name = 'categoria_crear.html'
    model = Categoria
    fields = ['nombre']
    success_url = reverse_lazy('lista_categorias')
    
class CategoriaUpdateView(LoginRequiredMixin, UpdateView):
    template_name = 'categoria_crear.html'   
    model = Categoria
    fields = ['nombre']
    success_url = reverse_lazy('lista_categorias')


class CategoriaDeleteView(LoginRequiredMixin, DeleteView):
    template_name = 'borrar_categoria.html'
    model = Categoria
    success_url = reverse_lazy('lista_categorias')
 
#Etiqueta 
   
class EtiquetaListView(LoginRequiredMixin, ListView):
    template_name = 'etiquetas_lista.html'
    model = Etiqueta
    context_object_name = 'etiquetas'


class EtiquetaCreateView(LoginRequiredMixin, CreateView):
    template_name = 'etiquetas_crear.html'
    model = Etiqueta
    fields = ['nombre']
    success_url = reverse_lazy('lista_etiqueta')
    
class EtiquetaUpdateView(LoginRequiredMixin, UpdateView):
    template_name = 'etiquetas_crear.html'   
    model = Etiqueta
    fields = ['nombre']
    success_url = reverse_lazy('lista_etiqueta')


class EtiquetaDeleteView(LoginRequiredMixin, DeleteView):
    template_name = 'borrar_etiqueta.html'
    model = Etiqueta
    success_url = reverse_lazy('lista_etiqueta')
    
    
    