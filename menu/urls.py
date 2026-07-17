from django.urls import path
from menu import views

menus_urlspatterns = ([
    path('', views.menu, name='menu'),
    path('order_request', views.order_request, name='order_request'),
    path('order_create', views.order_create, name='order_create'),
    path('order_thanks', views.order_thanks, name='thanks'),
], 'menus')
