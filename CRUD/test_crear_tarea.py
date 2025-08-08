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

@pytest.mark.order(4)
def test_crear_tarea_happy(driver):
    wait = WebDriverWait(driver, 10)
    
    # Crear directorio de capturas
    os.makedirs("capturas", exist_ok=True)
    
    try:
        # 1. Iniciar sesión
        print("🔹 Paso 1: Iniciando sesión...")
        driver.get("http://localhost:8101/login")
        time.sleep(2)
        
        # Ingresar credenciales
        email_field = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'ion-input[formcontrolname="email"] input')))
        email_field.send_keys("soyika3935@misehub.com")
        
        password_field = driver.find_element(By.CSS_SELECTOR, 'ion-input[formcontrolname="password"] input')
        password_field.send_keys("12121212")
        
        btn_login = driver.find_element(By.CSS_SELECTOR, 'ion-button[type="submit"]')
        driver.execute_script("arguments[0].click();", btn_login)
        time.sleep(3)

        # Verificar login exitoso
        assert "Mis Tareas" in driver.page_source or "Tareas" in driver.page_source
        print("Login exitoso")

        # 2. Abrir modal de creación
        print("🔹 Paso 2: Abriendo modal de creación...")
        fab_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'ion-fab-button[color="primary"]')))
        fab_button.click()
        time.sleep(2)

        # 3. Completar formulario
        print("🔹 Paso 3: Completando formulario...")
        
        # Nombre (entre 3-50 caracteres)
        nombre_field = driver.find_element(By.CSS_SELECTOR, 'ion-input[formcontrolname="nombre"] input')
        nombre_field.send_keys("Tarea de prueba automatizada")
        
        # Descripción (opcional, <200 caracteres)
        descripcion_field = driver.find_element(By.CSS_SELECTOR, 'ion-textarea[formcontrolname="descripcion"] textarea')
        descripcion_field.send_keys("Descripción de prueba para la tarea creada por Selenium")
        
        # Estado (por defecto pendiente)
        driver.execute_script("""
            document.querySelector('ion-select[formcontrolname="estado"]').value = 'pendiente';
            document.querySelector('ion-select[formcontrolname="estado"]').dispatchEvent(new Event('ionChange'));
        """)
        time.sleep(1)
        
        # Prioridad (seleccionamos alta)
        driver.execute_script("""
            document.querySelector('ion-select[formcontrolname="prioridad"]').value = 'alta';
            document.querySelector('ion-select[formcontrolname="prioridad"]').dispatchEvent(new Event('ionChange'));
        """)
        time.sleep(1)
        
        # Categoría (opcional)
        categoria_field = driver.find_element(By.CSS_SELECTOR, 'ion-input[formcontrolname="categoria"] input')
        categoria_field.send_keys("Trabajo")
        
        # 4. Establecer fecha de vencimiento
        print("🔹 Paso 4: Estableciendo fecha de vencimiento...")
        datetime_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'ion-datetime-button')))
        datetime_button.click()
        time.sleep(1)
        
        # Calcular fecha de mañana
        tomorrow = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
        
        # Establecer fecha usando JavaScript
        driver.execute_script(f"""
            const datetime = document.querySelector('ion-datetime');
            datetime.value = '{tomorrow}';
            datetime.confirm();
        """)
        time.sleep(2)

        # 5. Guardar la tarea
        print("🔹 Paso 5: Guardando tarea...")
        btn_guardar = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'ion-button[type="submit"]')))
        
        # Verificar que el botón está habilitado
        assert btn_guardar.get_attribute('disabled') is None, "El botón de guardar debería estar habilitado"
        
        driver.execute_script("arguments[0].click();", btn_guardar)
        time.sleep(3)

        # 6. Verificar creación exitosa
        print("🔹 Paso 6: Verificando creación...")
        assert "Tarea de prueba automatizada" in driver.page_source
        
        # Verificar que aparece en la lista
        tarea_creada = wait.until(EC.presence_of_element_located((By.XPATH, '//ion-card[contains(., "Tarea de prueba automatizada")]')))
        assert tarea_creada.is_displayed()
        
        print(" Prueba crear tarea (camino feliz) exitosa!")

        # 7. Captura de pantalla
        print("🔹 Paso 7: Tomando captura...")
        driver.save_screenshot("../capturas/crear_tarea_ok.png")
        print("Captura guardada")

    except Exception as e:
        print(f"Error durante la prueba: {str(e)}")
        driver.save_screenshot("capturas/crear_tarea_error.png")
        raise