from django.contrib import admin
from .models import Categoria, Producto

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'slug', 'color']
    prepopulated_fields = {'slug': ('nombre',)}

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'precio', 'es_nuevo', 'categoria', 'stock']
    list_filter  = ['es_nuevo', 'categoria']
    list_editable = ['precio', 'es_nuevo', 'stock']