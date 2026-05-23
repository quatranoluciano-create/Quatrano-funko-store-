from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Categoria, Producto

def home(request):
    context = {
        'categorias':       Categoria.objects.all(),
        'productos_nuevos': Producto.objects.filter(es_nuevo=True)[:5],
        'cart_count':       request.session.get('cart_count', 0),
    }
    return render(request, 'index.html', context)

def tienda(request):
    productos = Producto.objects.all()
    if request.GET.get('orden') == 'nuevo':
        productos = productos.filter(es_nuevo=True)
    return render(request, 'tienda.html', {'productos': productos})

def buscar(request):
    q = request.GET.get('q', '')
    resultados = Producto.objects.filter(nombre__icontains=q) if q else []
    return render(request, 'buscar.html', {'resultados': resultados, 'q': q})

def categoria(request, slug):
    cat = get_object_or_404(Categoria, slug=slug)
    productos = Producto.objects.filter(categoria=cat)
    return render(request, 'tienda.html', {'productos': productos, 'categoria': cat})

def agregar_carrito(request, producto_id):
    if request.method == 'POST':
        carrito = request.session.get('carrito', {})
        key = str(producto_id)
        carrito[key] = carrito.get(key, 0) + 1
        request.session['carrito'] = carrito
        request.session['cart_count'] = sum(carrito.values())
        messages.success(request, '¡Producto agregado al carrito!')
    return redirect(request.META.get('HTTP_REFERER', '/'))

def carrito(request):
    carrito = request.session.get('carrito', {})
    items = []
    total = 0
    for pid, cantidad in carrito.items():
        try:
            p = Producto.objects.get(id=int(pid))
            subtotal = p.precio * cantidad
            total += subtotal
            items.append({'producto': p, 'cantidad': cantidad, 'subtotal': subtotal})
        except Producto.DoesNotExist:
            pass
    return render(request, 'carrito.html', {'items': items, 'total': total})

def wishlist_toggle(request, producto_id):
    if request.method == 'POST':
        wishlist = request.session.get('wishlist', [])
        if producto_id in wishlist:
            wishlist.remove(producto_id)
        else:
            wishlist.append(producto_id)
        request.session['wishlist'] = wishlist
    return redirect(request.META.get('HTTP_REFERER', '/'))

def newsletter_suscribir(request):
    if request.method == 'POST':
        email = request.POST.get('email', '')
        if email:
            messages.success(request, f'¡Gracias! Te suscribiste con {email}.')
        else:
            messages.error(request, 'Ingresá un email válido.')
    return redirect('home')

def artistas(request):    return render(request, 'artistas.html')
def colecciones(request):    return render(request, 'colecciones.html')
def ofertas(request):
    productos_oferta = Producto.objects.all()[:4]
    return render(request, 'ofertas.html', {'productos_oferta': productos_oferta})
def blog(request):    return render(request, 'blog.html')
def cuenta(request):    return render(request, 'cuenta.html')
def ayuda(request):    return render(request, 'ayuda.html')
def terminos(request):    return render(request, 'terminos.html')
def privacidad(request):    return render(request, 'privacidad.html')

from rest_framework import viewsets
from .serializers import ProductoSerializer

class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer

def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    return render(request, 'detalle.html', {'producto': producto})


def detalle_blog(request, blog_id):
    articulos = {
        1: {'titulo': 'Nuevos Funkos de Bad Bunny para 2024', 'categoria': 'Lanzamiento', 'fecha': '22 Mayo 2024', 'emoji': '🎤', 'color': 'rosa', 'contenido': 'La colección más esperada del año ya está disponible. Bad Bunny llega a Pop Stage con tres nuevos modelos exclusivos inspirados en sus últimos álbumes. Cada Funko captura la esencia del artista con detalles únicos como su look característico y accesorios icónicos. No te pierdas esta colección limitada.'},
        2: {'titulo': 'Los 10 Funkos más buscados del año', 'categoria': 'Colección', 'fecha': '15 Mayo 2024', 'emoji': '🎸', 'color': 'morado', 'contenido': 'Los coleccionistas de todo el mundo buscan estos Funko Pop musicales. Desde Michael Jackson hasta Taylor Swift, estos son los más cotizados del momento. Te contamos cuáles son y dónde conseguirlos antes de que se agoten.'},
        3: {'titulo': 'Cómo cuidar tu colección de Funko Pop', 'categoria': 'Guía', 'fecha': '10 Mayo 2024', 'emoji': '🎵', 'color': 'oscuro', 'contenido': 'Mantener tu colección en perfecto estado es clave para conservar su valor. Te damos los mejores consejos: guardá tus Funkos alejados de la luz solar directa, en un lugar seco y a temperatura estable. Si los tenés en caja, no los apiles. Si los exponés sin caja, limpiálos con un paño suave.'},
        4: {'titulo': 'Taylor Swift Eras Tour: edición limitada', 'categoria': 'Exclusivo', 'fecha': '5 Mayo 2024', 'emoji': '🎧', 'color': 'rosa', 'contenido': 'La colección exclusiva de Taylor Swift inspirada en The Eras Tour llega a Pop Stage con diseños únicos de cada era musical. Desde el vestido dorado de Fearless hasta el look brillante de Reputation, cada Funko es una obra de arte coleccionable.'},
        5: {'titulo': 'La historia detrás de los Funko Pop musicales', 'categoria': 'Historia', 'fecha': '1 Mayo 2024', 'emoji': '🎼', 'color': 'morado', 'contenido': 'Los Funko Pop musicales comenzaron como una pequeña línea de productos en 2010 y hoy son los más vendidos de toda la marca. Artistas como Michael Jackson, David Bowie y Freddie Mercury fueron los primeros en tener su versión Funko, abriendo el camino para una de las colecciones más populares del mundo.'},
        6: {'titulo': 'Michael Jackson Thriller: 40 aniversario', 'categoria': 'Novedad', 'fecha': '28 Abril 2024', 'emoji': '🥁', 'color': 'oscuro', 'contenido': 'Celebramos 40 años del álbum más vendido de la historia con una edición especial del Funko de Michael Jackson en su icónico look de Thriller. Chaqueta roja, pantalón negro y ese estilo inconfundible que marcó una época. Disponible por tiempo limitado en Pop Stage.'},
    }
    articulo = articulos.get(blog_id)
    if not articulo:
        return redirect('blog')
    return render(request, 'detalle-blog.html', {'articulo': articulo})