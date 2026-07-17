from django.test import TestCase
from menu.forrms import OrderForm

class OrderFormtest(TestCase):
    
    def test_email_field(self):
        orderform = OrderForm()
        self.assertTrue(orderform.fields['email'].label == 'Email')

    def test_incomplete_field(self):
        datos = {
            'address':'Herrera tejeda 138',
            'email':'augusto@gmail.com'
        }
        orderform=OrderForm(datos)
        self.assertFalse(orderform.is_valid())