from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from selenium.webdriver.chrome.service import Service
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from menu.models import Menu as menu

class SeleniumTests(StaticLiveServerTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass() 
        PATH_WEB_DRIVER = r'C:\Users\augus\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe'
        cls.service = Service(PATH_WEB_DRIVER)
        cls.selenium = webdriver.Chrome(service=cls.service)
        cls.selenium.set_window_size(1200, 800)

    @classmethod
    def tearDownClass(cls):
        cls.selenium.quit()
        super().tearDownClass()

    def test_menu(self):
        n_menu = 10
        for id in range(n_menu):
            menu.objects.create(
                title = f'Título del mení {id}',
                description = f'Descripción del menú {id}',
                cost_menu = 500,
                order = id,
                active = True
            )
        # Se accede al link de servicios 
        browser = self.selenium
        url = self.live_server_url
        browser.get(url + '/menu/')
        time.sleep(10)
