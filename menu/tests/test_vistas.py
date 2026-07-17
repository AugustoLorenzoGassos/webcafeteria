from django.test import TestCase
from django.urls import reverse
from menu.models import Order

class OrderListViewTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        ordenes  = 10
        for id in range(ordenes):
            Order.objects.create(
                name = 'Orden numero ' + str(id),
                address = 'Dirección de la orden número ' + str(id),
                total = 200,
                email = f'correo_{id}@gmail.com'
            )

    def test_view_url_desired_location(self):
        resp = self.client.get('/menu/')
        self.assertEqual(resp.status_code, 200)

    def test_correct_template(self):
        resp = self.client.get('/menu/')
        self.assertEqual(resp.status_code, 200)
        self.assertTemplateUsed(resp, 'menu/menu.html')