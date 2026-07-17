from django.test import TestCase
from menu.models import Menu

class MenuModelTest(TestCase):
    @classmethod
    def test_not_empty(cls):
        menu = Menu(
            title = 'Comida de campeonato',
            description = 'Ven y disfruta de la final mundialista con nuestro menu finalista',
            cost_menu = 570.00,
            order = 10,
            active = True
        )

def test_cost_menu_label(self):
        menu = Menu.objects.get(id=1)
        field_label = menu._meta.get_field("cost_menu").verbose_name
        self.assertEqual(field_label, 'Costo del menú')