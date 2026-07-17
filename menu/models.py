from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

class Menu(models.Model):
    title = models.CharField(max_length=100, verbose_name='Título')
    description = models.CharField(max_length=100, verbose_name='Descripción' )
    cost_menu = models.DecimalField(default=0.0,max_digits=8, decimal_places=2, verbose_name='Costo del menú')
    order = models.IntegerField(verbose_name='Orden de presentación')
    active = models.BooleanField(verbose_name='Activo', default=True)
    created = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de creación')
    updated = models.DateTimeField(auto_now=True, verbose_name='Fecha de actualización')

    class Meta:
        verbose_name='Menu'
        verbose_name_plural = "Menus"
        ordering = ['order']

    def __str__(self):
        return self.title

class Food(models.Model):
    menu = models.ForeignKey(Menu, verbose_name='Menu', on_delete=models.CASCADE)
    name = models.CharField(max_length=100, verbose_name='Alimento')
    description = models.CharField(max_length=100, verbose_name='Descripción')
    cost = models.DecimalField(max_digits=8, decimal_places=2, verbose_name='Costo')
    previos_cost = models.DecimalField(max_digits=4, decimal_places=2, verbose_name='Costo previo')
    recomended = models.BooleanField(verbose_name='Recomendado', default=True)
    order = models.IntegerField(verbose_name='Orden de presentación')
    created = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de creación')
    updated = models.DateTimeField(auto_now=True, verbose_name='Fecha de actualización')
    
    class Meta:
        verbose_name='Alimento'
        verbose_name_plural = "Alimentos"
        ordering = ['order']
    
    def __str__(self):
        return self.name

class Order(models.Model):
    name = models.CharField(max_length=100, verbose_name='Nombre')
    address = models.CharField(max_length=200, verbose_name="Dirección")
    total = models.DecimalField(verbose_name='Total', max_digits=8, decimal_places=2)
    email = models.EmailField(verbose_name='Email')
    date = models.DateTimeField(auto_now_add=True, verbose_name='Fecha')

    class Meta:
        verbose_name = 'Pedido'
        verbose_name_plural = 'Pedidos'
        ordering = ['-date']        

    def __str__(self):
        return str(self.id)
    