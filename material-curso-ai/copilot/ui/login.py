import os
import subprocess
import logging
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.remote.remote_connection import LOGGER
from pages.login_page import LoginPage

EMAIL = "a@a"
SENHA = "a"

EMAIL_INVALIDO = "invalido@teste.com"
SENHA_INVALIDA = "invalida"


@pytest.fixture(scope="function")
def driver():
    LOGGER.setLevel(logging.WARNING)
    os.environ["WDM_LOG_LEVEL"] = "0"  # reduzir logs do webdriver-manager

    opts = Options()
    # Evita "DevTools listening..." e outros
    opts.add_experimental_option("excludeSwitches", ["enable-logging"])
    # Diminui nível de log do Chrome (0=INFO, 3=ERROR)
    opts.add_argument("--log-level=3")
    # (se rodar headless) opts.add_argument("--headless=new")

    # Redireciona o log do ChromeDriver para /dev/null (ou PIPE)
    service = Service(
        ChromeDriverManager().install(),
        log_output=subprocess.DEVNULL  # no Windows funciona também
    )

    driver = webdriver.Chrome(service=service, options=opts)
    yield driver
    driver.quit()


def test_login(driver):
    page = LoginPage(driver)
    page.open()
    page.login(EMAIL, SENHA)
    message = page.get_success_message()
    assert "Bem vindo" in message


def test_login_invalid(driver):
    page = LoginPage(driver)
    page.open()
    page.login(EMAIL_INVALIDO, SENHA_INVALIDA)
    message = page.get_error_message()
    print(f"Mensagem de erro: {message}")  # Para debug
    assert "Problemas com o login do usuário" in message
