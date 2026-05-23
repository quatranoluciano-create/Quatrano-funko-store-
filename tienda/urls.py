from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'api/productos', views.ProductoViewSet)

urlpatterns = [
    path('',                             views.home,                name='home'),
    path('tienda/',                      views.tienda,              name='tienda'),
    path('buscar/',                      views.buscar,              name='buscar'),
    path('artistas/',                    views.artistas,            name='artistas'),
    path('colecciones/',                 views.colecciones,         name='colecciones'),
    path('ofertas/',                     views.ofertas,             name='ofertas'),
    path('blog/',                        views.blog,                name='blog'),
    path('cuenta/',                      views.cuenta,              name='cuenta'),
    path('carrito/',                     views.carrito,             name='carrito'),
    path('categoria/<slug:slug>/',       views.categoria,           name='categoria'),
    path('agregar/<int:producto_id>/',   views.agregar_carrito,     name='agregar_carrito'),
    path('wishlist/<int:producto_id>/',  views.wishlist_toggle,     name='wishlist_toggle'),
    path('newsletter/',                  views.newsletter_suscribir,name='newsletter_suscribir'),
    path('ayuda/',                       views.ayuda,               name='ayuda'),
    path('terminos/',                    views.terminos,            name='terminos'),
    path('privacidad/',                  views.privacidad,          name='privacidad'),
    path('',                             include(router.urls)),
    path('producto/<int:producto_id>/', views.detalle_producto, name='detalle_producto'),
    path('blog/<int:blog_id>/', views.detalle_blog, name='detalle_blog'),
]