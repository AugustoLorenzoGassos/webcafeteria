from django.forms import ModelForm, TextInput, Textarea, NumberInput, EmailInput
from menu.models import Menu, Order
from django_ckeditor_5.widgets import CKEditor5Widget

class OrderForm(ModelForm): 
    class Meta: 
        model = Order
        fields = ['name', 'address', 'total', 'email']
        widgets = {
            'name':TextInput(attrs={'class':'form-control', 'placeholder':'Nombre'}),
            'address':TextInput(attrs={'class':'form-control', 'placeholder':'Dirección'}),
            'email':EmailInput(attrs={'class':'form-control', 'placeholder':'Email'}),
            'total':TextInput(attrs={'class':'form-control', 'readonly':'readonly'}),
        }
