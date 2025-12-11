from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException


def test_login_sucesso():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()

    try:
        driver.get("https://seubarriga.wcaquino.me/login")
        wait = WebDriverWait(driver, 10)

        campo_email = wait.until(
            EC.visibility_of_element_located((By.NAME, "email"))
        )
        campo_email.send_keys("tena6822@uorak.com")

        campo_senha = driver.find_element(By.NAME, "senha")
        campo_senha.send_keys("123456")

        botao_entrar = driver.find_element(By.XPATH, "//button[text()='Entrar']")
        botao_entrar.click()   # ← ESSENCIAL

        mensagem = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//div[@class='alert alert-success']")
            )
        )

        if "Bem vindo" in mensagem.text:
            print("✔ Login bem-sucedido!")
        else:
            print("❌ Texto inesperado:", mensagem.text)

    except TimeoutException:
        print("❌ Elemento não apareceu a tempo (timeout).")
    except Exception as e:
        print(f"❌ O teste falhou: {e}")
    finally:
        driver.quit()


if __name__ == "__main__":
    test_login_sucesso()
