import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime, timedelta
import time
import os

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()
@pytest.mark.order(5)
def test_editar_tarea(driver):
    wait = WebDriverWait(driver, 10)
    
    # Crear directorio de capturas
    os.makedirs("capturas", exist_ok=True)

    try:
        print("🔹 Paso 1: Iniciando sesión...")
        driver.get("http://localhost:8101/login")
        time.sleep(2)

        email_field = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'ion-input[formcontrolname="email"] input')))
        email_field.send_keys("soyika3935@misehub.com")

        password_field = driver.find_element(By.CSS_SELECTOR, 'ion-input[formcontrolname="password"] input')
        password_field.send_keys("12121212")

        btn_login = driver.find_element(By.CSS_SELECTOR, 'ion-button[type="submit"]')
        driver.execute_script("arguments[0].click();", btn_login)
        time.sleep(3)

        assert "Mis Tareas" in driver.page_source or "Tareas" in driver.page_source
        print("✅ Login exitoso")

        print("🔹 Paso 2: Buscando tarea a editar...")
        tarea_card = wait.until(EC.presence_of_element_located((By.XPATH, '//ion-card[contains(., "Tarea de prueba automatizada")]')))
        assert tarea_card.is_displayed()

        print("🔹 Paso 3: Abriendo menú de opciones de la tarea...")
        btn_opciones = tarea_card.find_element(By.CSS_SELECTOR, 'ion-button[color="medium"]')
        driver.execute_script("arguments[0].click();", btn_opciones)
        time.sleep(1)

        print("🔹 Paso 4: Haciendo clic en botón Editar...")
        btn_editar = tarea_card.find_element(By.XPATH, './/ion-button[contains(., "Editar")]')
        driver.execute_script("arguments[0].click();", btn_editar)
        time.sleep(2)

        print("🔹 Paso 5: Editando datos del formulario...")
        nombre_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'ion-input[formcontrolname="nombre"] input')))
        nombre_input.clear()
        nombre_input.send_keys("Tarea editada Selenium")

        descripcion_textarea = driver.find_element(By.CSS_SELECTOR, 'ion-textarea[formcontrolname="descripcion"] textarea')
        descripcion_textarea.clear()
        descripcion_textarea.send_keys("Descripción actualizada por Selenium")

        categoria_input = driver.find_element(By.CSS_SELECTOR, 'ion-input[formcontrolname="categoria"] input')
        categoria_input.clear()
        categoria_input.send_keys("Pruebas")

        # Cambiar estado a "en-progreso"
        driver.execute_script("""
            const estadoSelect = document.querySelector('ion-select[formcontrolname="estado"]');
            estadoSelect.value = 'en-progreso';
            estadoSelect.dispatchEvent(new Event('ionChange'));
        """)
        time.sleep(1)

        # Cambiar prioridad a "media"
        driver.execute_script("""
            const prioridadSelect = document.querySelector('ion-select[formcontrolname="prioridad"]');
            prioridadSelect.value = 'media';
            prioridadSelect.dispatchEvent(new Event('ionChange'));
        """)
        time.sleep(1)

        # Cambiar fecha a 3 días después de hoy
        print("🔹 Paso 6: Estableciendo nueva fecha de vencimiento...")
        datetime_button = driver.find_element(By.CSS_SELECTOR, 'ion-datetime-button')
        datetime_button.click()
        time.sleep(1)

        nueva_fecha = (datetime.now() + timedelta(days=3)).strftime('%Y-%m-%d')
        driver.execute_script(f"""
            const datetime = document.querySelector('ion-datetime');
            datetime.value = '{nueva_fecha}';
            datetime.confirm();
        """)
        time.sleep(2)

        print("🔹 Paso 7: Guardando cambios...")
        btn_guardar = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'ion-button[type="submit"]')))
        assert btn_guardar.get_attribute('disabled') is None
        driver.execute_script("arguments[0].click();", btn_guardar)
        time.sleep(3)

        print("🔹 Paso 8: Verificando actualización...")
        assert "Tarea editada Selenium" in driver.page_source
        tarea_editada = wait.until(EC.presence_of_element_located((By.XPATH, '//ion-card[contains(., "Tarea editada Selenium")]')))
        assert tarea_editada.is_displayed()
        print("✅ Prueba edición exitosa!")

        print("🔹 Paso 9: Tomando captura...")
        driver.save_screenshot("../capturas/editar_tarea_ok.png")
        print("📸 Captura guardada")

    except Exception as e:
        print(f"❌ Error durante la prueba: {str(e)}")
        driver.save_screenshot("capturas/editar_tarea_error.png")
        raise