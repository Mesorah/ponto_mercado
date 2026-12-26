from django.test import LiveServerTestCase
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.browser import get_chrome_driver


class PontoTest(LiveServerTestCase):
    def setUp(self):
        self.browser = get_chrome_driver()

    def test_user_location(self):
        # Usuário, indo ao local correto, tenta burlar o sistema
        # e tenta bater ponto fora do local
        self.browser.get(self.live_server_url)
        self.browser.find_element(By.ID, 'button').click()

        error_message = WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, 'error')
            )
        ).text

        self.assertIn('Mensagem de erro genérica', error_message)

        # Ele recebe a mensagem de erro, e espera chegar no lugar certo
        self.browser.find_element(By.ID, 'button').click()

        # Tenta novamente, agora, no lugar correto, e,
        # recebe a mensagem de sucesso
        success_message = WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, 'success')
            )
        ).text

        self.assertIn('Mensagem de sucesso genérica', success_message)
