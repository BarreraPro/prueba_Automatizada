import os
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Fixture para crear y cerrar el driver
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

# Crear carpeta para capturas si no existe
os.makedirs("capturas", exist_ok=True)
@pytest.mark.order(2)
def login_with_password(driver, password):
    driver.get("http://localhost:8101/login")
    time.sleep(2)

   
    driver.find_element(By.CSS_SELECTOR, 'ion-input[formcontrolname="email"] input').clear()
    driver.find_element(By.CSS_SELECTOR, 'ion-input[formcontrolname="email"] input').send_keys("soyika3935@misehub.com")

    
    driver.find_element(By.CSS_SELECTOR, 'ion-input[formcontrolname="password"] input').clear()
    driver.find_element(By.CSS_SELECTOR, 'ion-input[formcontrolname="password"] input').send_keys(password)

    
    driver.find_element(By.CSS_SELECTOR, 'ion-input[formcontrolname="email"] input').click()
    time.sleep(1)

    
    button = driver.find_element(By.CSS_SELECTOR, 'ion-button[type="submit"]')
    driver.execute_script("arguments[0].click();", button)
    time.sleep(2)

def test_login_password_too_short(driver):
    print("🔹 Probando login con contraseña menor al mínimo...")
    login_with_password(driver, "123")  # 3 caracteres

    assert "Tareas" not in driver.page_source, "El login no debió ser exitoso con contraseña corta"
    print("✔ Login bloqueado por contraseña demasiado corta")

    screenshot_path = os.path.join("../capturas", "login_minimo_invalido.png")
    driver.save_screenshot(screenshot_path)

def test_login_password_too_long(driver):
    print("🔹 Probando login con contraseña mayor al máximo...")

    
    long_password = "A"*13
    login_with_password(driver, long_password)

    assert "Tareas" not in driver.page_source, "El login no debió ser exitoso con contraseña demasiado larga"
    print("✔ Login bloqueado por contraseña demasiado larga")

    screenshot_path = os.path.join("capturas", "login_maximo_invalido.png")
    driver.save_screenshot(screenshot_path)
