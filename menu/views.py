from django.shortcuts import render
from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse_lazy
from django.contrib.admin.views.decorators import staff_member_required
from django.views.decorators.http import require_POST

from menu.models import Menu, Food, Order
from .forrms import OrderForm

import json

def menu(request):
    menus = Menu.objects.all()
    return render(request, 'menu/menu.html', {'menus': menus})

@require_POST
def order_request(request):
    order = []
    total = 0
    try:
        data_order = json.loads(request.POST['data_order'])
        for key, qty in data_order.items():
            detail = {}
            service  = Menu.objects.get(pk=int(key))
            detail['title'] = service.title
            detail['cost_menu'] = float(service.cost_menu)
            detail['qty'] = qty            
            detail['sub_total'] = float(service.cost_menu) * qty
            total += detail['sub_total']
            order.append(detail)
    except json.JSONDecodeError as e:
        print(f"Error parsing. Details: {e}") 
    # Se guarda el total y el detalle del pedido en la sesión
    request.session['total_order'] = total
    request.session['detail_order'] = order
    return render(request, 'menu/detail_order.html', {'order':order, 'total':total})        

def order_create(request):
    # Get total
    total = request.session.get('total_order')
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse_lazy('menus:thanks'))            
    else:  # Método get
        form = OrderForm(initial={'total':total})
    return render(request, 'menu/order_create.html', {'form': form})

def order_thanks(request):
    return render(request, 'menu/order_thanks.html')