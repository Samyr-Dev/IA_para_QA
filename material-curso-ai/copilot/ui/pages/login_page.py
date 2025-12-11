from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    EMAIL_INPUT = (By.ID, "email")
    SENHA_INPUT = (By.ID, "senha")
    ENTRAR_BUTTON = (By.XPATH, "//button[text()='Entrar']")
    SUCCESS_MESSAGE = (By.XPATH, "//div[@class='alert alert-success']")
    ERROR_MESSAGE = (By.XPATH, "//div[@class='alert alert-danger']")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get("https://seubarriga.wcaquino.me/")

    def login(self, email, senha):
        email_input = self.driver.find_element(*self.EMAIL_INPUT)
        email_input.clear()
        email_input.send_keys(email)

        senha_input = self.driver.find_element(*self.SENHA_INPUT)
        senha_input.clear()
        senha_input.send_keys(senha)

        entrar_button = self.driver.find_element(*self.ENTRAR_BUTTON)
        entrar_button.click()

    def get_success_message(self):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.SUCCESS_MESSAGE)
        )
        return self.driver.find_element(*self.SUCCESS_MESSAGE).text

    def get_error_message(self):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.ERROR_MESSAGE)
        )
        return self.driver.find_element(*self.ERROR_MESSAGE).text
