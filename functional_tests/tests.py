from django.contrib.auth.models import User
from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.browser import get_chrome_driver


class PontoTest(StaticLiveServerTestCase):
    def setUp(self):
        self.browser = get_chrome_driver()

        self.username = 'user_test'
        self.password = '123'

        self.user = User.objects.create_user(
            username=self.username,
            password=self.password
        )

        self.browser.get(self.live_server_url)

        username = self.browser.find_element(By.ID, 'id_username')
        username.send_keys(self.username)

        password = self.browser.find_element(By.ID, 'id_password')
        password.send_keys(self.password)

        password.submit()

        self.browser.execute_cdp_cmd(
            'Browser.grantPermissions',
            {
                'origin': self.live_server_url,
                'permissions': ['geolocation'],
            }
        )

        self.browser.execute_cdp_cmd(
            'Emulation.setGeolocationOverride',
            {
                'latitude': -23.040000,
                'longitude': -50.090000,
                'accuracy': 10,
            }
        )

    def test_user_location(self):
        # Usuário, indo ao local correto, tenta burlar o sistema
        # e tenta bater ponto fora do local
        self.browser.get(self.live_server_url)

        self.browser.find_element(By.CLASS_NAME, 'button').click()

        error_message = WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, 'errorlist')
            )
        ).text

        self.assertIn(
            'Você está fora do raio permitido para bater o ponto.',
            error_message
        )

        # Ele recebe a mensagem de erro, e espera chegar no lugar certo
        self.browser.execute_cdp_cmd(
            'Emulation.setGeolocationOverride',
            {
                'latitude': -23.0336191,
                'longitude': -50.0823099,
                'accuracy': 10,
            }
        )

        self.browser.find_element(By.CLASS_NAME, 'button').click()

        # Tenta novamente, agora, no lugar correto, e,
        # recebe a mensagem de sucesso
        success_message = WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, 'success')
            )
        ).text

        self.assertIn('OBRIGADO!', success_message)
