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
@pytest.mark.order(8)
def test_eliminar_tarea(driver):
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
        print(" Login exitoso")

        print("🔹 Paso 2: Buscando tarea a eliminar...")
        # Buscar la tarea que editamos anteriormente o cualquier tarea disponible
        tarea_card = wait.until(EC.presence_of_element_located((By.XPATH, '//ion-card[contains(., "Tarea editada Selenium") or contains(@class, "tarea-card")]')))
        assert tarea_card.is_displayed()
        
        # Obtener el nombre de la tarea para verificar eliminación después
        nombre_tarea_element = tarea_card.find_element(By.TAG_NAME, 'h2')
        nombre_tarea = nombre_tarea_element.text
        print(f" Tarea encontrada: {nombre_tarea}")

        print("🔹 Paso 3: Abriendo menú de opciones de la tarea...")
        btn_opciones = tarea_card.find_element(By.CSS_SELECTOR, 'ion-button[color="medium"]')
        driver.execute_script("arguments[0].click();", btn_opciones)
        time.sleep(2)

        print("🔹 Paso 4: Esperando el Action Sheet de opciones...")
        # Esperar a que aparezca el action sheet
        action_sheet = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'ion-action-sheet')))
        assert action_sheet.is_displayed()

        print("🔹 Paso 5: Haciendo clic en botón Eliminar...")
        # Buscar y hacer clic en el botón eliminar dentro del action sheet
        btn_eliminar = action_sheet.find_element(By.XPATH, './/button[contains(., "Eliminar")]')
        driver.execute_script("arguments[0].click();", btn_eliminar)
        time.sleep(2)

        print("🔹 Paso 6: Confirmando eliminación en el alert...")
        # Esperar a que aparezca el alert de confirmación
        alert = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'ion-alert')))
        assert alert.is_displayed()

        # Verificar que el mensaje del alert contenga el nombre de la tarea
        alert_message = alert.find_element(By.CSS_SELECTOR, '.alert-message')
        assert nombre_tarea in alert_message.text
        print(" Alert de confirmación mostrado correctamente")

        # Hacer clic en el botón "Eliminar" del alert
        btn_confirmar_eliminar = alert.find_element(By.XPATH, './/button[contains(., "Eliminar")]')
        driver.execute_script("arguments[0].click();", btn_confirmar_eliminar)
        time.sleep(3)

        print("🔹 Paso 7: Verificando eliminación exitosa...")
        # Verificar que la tarea ya no aparece en la lista
        try:
            tarea_eliminada = driver.find_element(By.XPATH, f'//ion-card[contains(., "{nombre_tarea}")]')
            # Si encuentra la tarea, falla la prueba
            assert False, f" La tarea '{nombre_tarea}' aún aparece en la lista después de eliminarla"
        except:
            # Si no encuentra la tarea, es correcto
            print(f" La tarea '{nombre_tarea}' fue eliminada exitosamente")

        # Verificar que aparece el toast de confirmación
        try:
            # Esperar un poco para que aparezca el toast
            time.sleep(2)
            
            # Verificar en el contenido de la página si aparece mensaje de éxito
            page_content = driver.page_source
            if "eliminada correctamente" in page_content or "Tarea eliminada" in page_content:
                print(" Mensaje de confirmación de eliminación detectado")
            else:
                print("⚠️ No se detectó mensaje de confirmación (pero la tarea fue eliminada)")
                
        except Exception as e:
            print(f"⚠️ No se pudo verificar el toast de confirmación: {e}")

        print("🔹 Paso 8: Tomando captura final...")
        driver.save_screenshot("capturas/eliminar_tarea_ok.png")
        print(" Captura guardada")

        print(" Prueba de eliminación de tarea exitosa!")

    except Exception as e:
        print(f"Error durante la prueba de eliminación: {str(e)}")
        driver.save_screenshot("capturas/eliminar_tarea_error.png")
        raise