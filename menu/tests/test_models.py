from django.test import TestCase
from menu.models import Menu

class MenuModelTest(TestCase):
    def test_not_empty(self):
        menu = Menu(
            title = 'Comida de campeonato',
            description = 'Ven y disfruta de la final mundialista con nuestro menu finalista',
            cost_menu = 570.00,
            order = 10,
            active = True
        )
        menu.save()
        menus = Menu.objects.all()
        self.assertIs(len(menus) >0, True)
        self.assertEqual(menus[0].title, 'Comida de campeonato')



