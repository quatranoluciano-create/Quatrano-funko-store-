from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    slug   = models.SlugField(unique=True)
    imagen = models.ImageField(upload_to='categorias/', blank=True, null=True)
    emoji  = models.CharField(max_length=10, blank=True, default='🎵')
    color  = models.CharField(max_length=20, default='dark')

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('categoria', args=[self.slug])

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    nombre    = models.CharField(max_length=200)
    subtitulo = models.CharField(max_length=200, blank=True)
    precio    = models.DecimalField(max_digits=10, decimal_places=2)
    imagen    = models.ImageField(upload_to='productos/', blank=True, null=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True)
    es_nuevo  = models.BooleanField(default=False)
    stock     = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.nombre