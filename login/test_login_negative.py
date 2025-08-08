from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import pytest

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get("http://localhost:8101/login")
    yield driver
    driver.quit()
@pytest.mark.order(3)
def test_usuario_valido_contrasena_incorrecta(driver):
    print(" Test: Usuario válido con contraseña incorrecta")
    
   
    if not os.path.exists("../capturas"):
        os.makedirs("../capturas")
    
    
    WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.TAG_NAME, 'ion-input'))
    )
    
    # Ingresar credenciales
    email_input = driver.find_element(By.CSS_SELECTOR, 'ion-input[formcontrolname="email"]')
    email_input.click()
    email_input.find_element(By.TAG_NAME, 'input').send_keys("soyika3935@misehub.com")
    
    password_input = driver.find_element(By.CSS_SELECTOR, 'ion-input[formcontrolname="password"]')
    password_input.click()
    password_input.find_element(By.TAG_NAME, 'input').send_keys("1111111111")
    
    # Hacer clic en el botón
    button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, 'ion-button[type="submit"]'))
    )
    button.click()
    
    # Esperar y verificar
    time.sleep(3)
    assert "Tareas" not in driver.page_source, "Ingresó con contraseña incorrecta"
    driver.save_screenshot("capturas/login_contrasena_incorrecta.png")
    
    # Verificar mensaje de error en toast
    try:
        WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.XPATH, "//*[contains(., 'incorrecta')]"))
        )
        print(" Mensaje de error por contraseña incorrecta encontrado")
    except:
        print(" No se encontró mensaje de error por contraseña incorrecta")