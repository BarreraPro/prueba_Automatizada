import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()
@pytest.mark.order(6)
def test_prueba_limites_descripcion(driver):
    wait = WebDriverWait(driver, 10)
    
    # Crear directorio de capturas
    os.makedirs("capturas", exist_ok=True)

    try:
        # 1. Iniciar sesión
        print("🔹 Paso 1: Iniciando sesión...")
        driver.get("http://localhost:8101/login")
        time.sleep(2)

        email_field = wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, 'ion-input[formcontrolname="email"] input')))
        email_field.send_keys("soyika3935@misehub.com")

        password_field = driver.find_element(
            By.CSS_SELECTOR, 'ion-input[formcontrolname="password"] input')
        password_field.send_keys("12121212")

        btn_login = driver.find_element(By.CSS_SELECTOR, 'ion-button[type="submit"]')
        driver.execute_script("arguments[0].click();", btn_login)
        time.sleep(3)

        assert "Mis Tareas" in driver.page_source or "Tareas" in driver.page_source
        print("Login exitoso")

        # 2. Abrir modal
        print("🔹 Paso 2: Abriendo modal de creación...")
        fab_button = wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, 'ion-fab-button[color="primary"]')))
        fab_button.click()
        time.sleep(2)

        # 3. Configurar campos obligatorios como válidos
        print("🔹 Paso 3: Configurando nombre y otros campos válidos...")
        nombre_field = driver.find_element(
            By.CSS_SELECTOR, 'ion-input[formcontrolname="nombre"] input')
        nombre_field.send_keys("Tarea válida")

        # Seleccionar estado y prioridad (valores por defecto)
        driver.execute_script("""
            document.querySelector('ion-select[formcontrolname="estado"]').value = 'pendiente';
            document.querySelector('ion-select[formcontrolname="estado"]').dispatchEvent(new Event('ionChange'));
        """)
        time.sleep(1)

        driver.execute_script("""
            document.querySelector('ion-select[formcontrolname="prioridad"]').value = 'media';
            document.querySelector('ion-select[formcontrolname="prioridad"]').dispatchEvent(new Event('ionChange'));
        """)
        time.sleep(1)

        # 4. Probar límites de descripción (200 caracteres)
        print("🔹 Paso 4: Probando límites de descripción...")
        descripcion_field = driver.find_element(
            By.CSS_SELECTOR, 'ion-textarea[formcontrolname="descripcion"] textarea')
        btn_guardar = wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, 'ion-button[type="submit"]')))

        # Caso 1: Descripción vacía (válido porque es opcional)
        descripcion_field.clear()
        time.sleep(1)
        
        if btn_guardar.get_attribute('disabled') is None:
            print(" Descripción vacía aceptada (campo opcional)")
        else:
            print("Botón deshabilitado con descripción vacía (aunque debería ser opcional)")

        # Caso 2: Descripción con 200 caracteres (límite máximo)
        descripcion_field.clear()
        descripcion_200 = "D" * 200
        descripcion_field.send_keys(descripcion_200)
        time.sleep(1)

        if btn_guardar.get_attribute('disabled') is None:
            print(" Descripción con 200 caracteres aceptada")
        else:
            print(" Botón deshabilitado con 200 caracteres (debería ser válido)")

        # Caso 3: Descripción con 201 caracteres (inválido)
        descripcion_field.clear()
        descripcion_field.send_keys(descripcion_200 + "X")
        time.sleep(1)

        if btn_guardar.get_attribute('disabled') is not None:
            print(" Botón deshabilitado con 201 caracteres (comportamiento esperado)")
        else:
            print(" Botón habilitado con 201 caracteres (debería estar deshabilitado)")

        # Verificar mensaje de error para >200 caracteres
        try:
            error_element = wait.until(EC.presence_of_element_located(
                (By.XPATH, '//*[contains(text(), "200 caracteres") or contains(text(), "demasiado larga")]')))
            print(f" Mensaje de error encontrado: '{error_element.text}'")
        except:
            print("No se visualizó mensaje de error para >200 caracteres")

        # 5. Captura
        print("🔹 Paso 5: Tomando captura...")
        driver.save_screenshot("../capturas/prueba_limites_descripcion.png")
        print(" Captura guardada")

        print("🔹 Prueba de límites de descripción completada!")

    except Exception as e:
        print(f" Error crítico durante la prueba: {str(e)}")
        driver.save_screenshot("capturas/prueba_limites_descripcion_error.png")
        raise