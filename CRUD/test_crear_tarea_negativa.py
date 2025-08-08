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
@pytest.mark.order(7)
def test_prueba_negativa_titulo_vacio(driver):
    wait = WebDriverWait(driver, 1)
    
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

        # 3. Completar formulario con nombre vacío
        print("🔹 Paso 3: Intentando crear tarea con título vacío...")
        nombre_field = driver.find_element(
            By.CSS_SELECTOR, 'ion-input[formcontrolname="nombre"] input')
        nombre_field.send_keys("")

        descripcion_field = driver.find_element(
            By.CSS_SELECTOR, 'ion-textarea[formcontrolname="descripcion"] textarea')
        descripcion_field.send_keys("Descripción válida para la prueba")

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

        # 4. Intentar guardar
        print("🔹 Paso 4: Intentando guardar tarea inválida...")
        btn_guardar = wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, 'ion-button[type="submit"]')))

        if btn_guardar.get_attribute('disabled') is None:
            print("El botón de guardar está habilitado cuando debería estar deshabilitado")
            driver.execute_script("arguments[0].click();", btn_guardar)
            time.sleep(2)
            assert "Tarea de prueba" not in driver.page_source, "Se creó una tarea con título vacío"
        else:
            print("El botón de guardar está deshabilitado (comportamiento esperado)")

        # 5. Verificar mensaje de error
        print("🔹 Paso 5: Verificando mensaje de error...")
        mensajes_esperados = [
            'El nombre es obligatorio',
            'El título es obligatorio',
            'El título debe tener entre 3 y 50 caracteres',
            'Nombre requerido',
            'Campo obligatorio'
        ]

        error_encontrado = False
        for mensaje in mensajes_esperados:
            try:
                error_element = wait.until(EC.presence_of_element_located(
                    (By.XPATH, f'//*[contains(text(), "{mensaje}")]')))
                if error_element.is_displayed():
                    print(f" Mensaje de error encontrado: '{error_element.text}'")
                    error_encontrado = True
                    break
            except:
                continue

        if not error_encontrado:
            error_elements = driver.find_elements(By.CSS_SELECTOR, 'ion-note[color="danger"], .error-message, .validation-error')
            for el in error_elements:
                if el.is_displayed() and el.text.strip():
                    print(f" Mensaje de error genérico encontrado: '{el.text.strip()}'")
                    error_encontrado = True
                    break

        assert error_encontrado, "No se encontró ningún mensaje de error visible"

        # 6. Captura
        print("🔹 Paso 6: Tomando captura...")
        driver.save_screenshot("capturas/prueba_negativa_titulo_vacio.png")
        print(" Captura guardada")

        print(" Prueba negativa (título vacío) completada con éxito!")

    except Exception as e:
        print(f" Error durante la prueba negativa: {str(e)}")
        driver.save_screenshot("capturas/prueba_negativa_titulo_vacio_error.png")
        raise