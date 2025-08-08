import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time
import os

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.mark.order(9)
def test_ver_tareas_por_estado(driver):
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

        print("🔹 Paso 2: Verificando estadísticas en el header...")
       
        stats_container = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '.estadisticas-header')))
        assert stats_container.is_displayed()
        
       
        stat_cards = driver.find_elements(By.CSS_SELECTOR, '.stat-card')
        assert len(stat_cards) >= 4, "No se encontraron las 4 estadísticas esperadas"
        
        estadisticas = {}
        for i, card in enumerate(stat_cards[:4]):  # Solo tomar las primeras 4
            number_element = card.find_element(By.CSS_SELECTOR, '.stat-number')
            label_element = card.find_element(By.CSS_SELECTOR, '.stat-label')
            
            number = number_element.text.strip()
            label = label_element.text.strip().lower()
            
            estadisticas[label] = int(number) if number.isdigit() else 0
            print(f" {label_element.text}: {number}")
        
        print(" Estadísticas cargadas correctamente")

        print("Paso 3: Verificando filtros de segmentos...")
        # Verificar que los filtros están presentes
        segment = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'ion-segment')))
        assert segment.is_displayed()
        
        # Obtener todos los botones de segmento
        segment_buttons = segment.find_elements(By.CSS_SELECTOR, 'ion-segment-button')
        filtros_esperados = ['todas', 'pendiente', 'en-progreso', 'completada']
        
        assert len(segment_buttons) == 4, f"Se esperaban 4 filtros, se encontraron {len(segment_buttons)}"
        print(" Filtros de segmentos encontrados")

        print("🔹 Paso 4: Probando filtro 'Todas'...")
        driver.save_screenshot("capturas/filtro_todas_antes.png")
        
        # Hacer clic en "Todas"
        btn_todas = driver.find_element(By.CSS_SELECTOR, 'ion-segment-button[value="todas"]')
        driver.execute_script("arguments[0].click();", btn_todas)
        time.sleep(2)
        
        # Contar tareas mostradas
        tareas_todas = driver.find_elements(By.CSS_SELECTOR, '.tarea-card')
        count_todas = len(tareas_todas)
        print(f" Filtro 'Todas': {count_todas} tareas mostradas")
        driver.save_screenshot("capturas/filtro_todas_despues.png")

        print(" Paso 5: Probando filtro 'Pendientes'...")
        btn_pendientes = driver.find_element(By.CSS_SELECTOR, 'ion-segment-button[value="pendiente"]')
        driver.execute_script("arguments[0].click();", btn_pendientes)
        time.sleep(2)
        
        tareas_pendientes = driver.find_elements(By.CSS_SELECTOR, '.tarea-card')
        count_pendientes = len(tareas_pendientes)
        print(f"Filtro 'Pendientes': {count_pendientes} tareas mostradas")
        
        # Verificar que las tareas mostradas son realmente pendientes
        if count_pendientes > 0:
            for tarea in tareas_pendientes[:3]:  # Verificar solo las primeras 3
                try:
                    chip_estado = tarea.find_element(By.CSS_SELECTOR, 'ion-chip')
                    estado_text = chip_estado.text.lower()
                    assert 'pendiente' in estado_text, f"Tarea no es pendiente: {estado_text}"
                except Exception as e:
                    print(f"⚠️ No se pudo verificar estado de tarea: {e}")
        
        driver.save_screenshot("capturas/filtro_pendientes.png")

        print("🔹 Paso 6: Probando filtro 'En Progreso'...")
        btn_progreso = driver.find_element(By.CSS_SELECTOR, 'ion-segment-button[value="en-progreso"]')
        driver.execute_script("arguments[0].click();", btn_progreso)
        time.sleep(2)
        
        tareas_progreso = driver.find_elements(By.CSS_SELECTOR, '.tarea-card')
        count_progreso = len(tareas_progreso)
        print(f"Filtro 'En Progreso': {count_progreso} tareas mostradas")
        
        # Verificar que las tareas mostradas están en progreso
        if count_progreso > 0:
            for tarea in tareas_progreso[:3]:
                try:
                    chip_estado = tarea.find_element(By.CSS_SELECTOR, 'ion-chip')
                    estado_text = chip_estado.text.lower()
                    assert 'progreso' in estado_text or 'en-progreso' in estado_text, f"Tarea no está en progreso: {estado_text}"
                except Exception as e:
                    print(f"⚠️ No se pudo verificar estado de tarea: {e}")
        
        driver.save_screenshot("capturas/filtro_en_progreso.png")

        print("🔹 Paso 7: Probando filtro 'Completadas'...")
        btn_completadas = driver.find_element(By.CSS_SELECTOR, 'ion-segment-button[value="completada"]')
        driver.execute_script("arguments[0].click();", btn_completadas)
        time.sleep(2)
        
        tareas_completadas = driver.find_elements(By.CSS_SELECTOR, '.tarea-card')
        count_completadas = len(tareas_completadas)
        print(f"Filtro 'Completadas': {count_completadas} tareas mostradas")
        
        # Verificar que las tareas mostradas están completadas
        if count_completadas > 0:
            for tarea in tareas_completadas[:3]:
                try:
                    # Verificar si tiene la clase 'completada'
                    clase_tarea = tarea.get_attribute('class')
                    if 'completada' not in clase_tarea:
                        # Si no tiene la clase, verificar por el chip
                        chip_estado = tarea.find_element(By.CSS_SELECTOR, 'ion-chip')
                        estado_text = chip_estado.text.lower()
                        assert 'completada' in estado_text, f"Tarea no está completada: {estado_text}"
                except Exception as e:
                    print(f" No se pudo verificar estado de tarea: {e}")
        
        driver.save_screenshot("capturas/filtro_completadas.png")

        print("Paso 8: Verificando estado vacío...")
        # Si algún filtro no tiene tareas, verificar el estado vacío
        filtros_a_probar = [
            ('pendiente', 'Pendientes'),
            ('en-progreso', 'En Progreso'),
            ('completada', 'Completadas')
        ]
        
        for valor_filtro, nombre_filtro in filtros_a_probar:
            btn_filtro = driver.find_element(By.CSS_SELECTOR, f'ion-segment-button[value="{valor_filtro}"]')
            driver.execute_script("arguments[0].click();", btn_filtro)
            time.sleep(1)
            
            tareas_filtradas = driver.find_elements(By.CSS_SELECTOR, '.tarea-card')
            if len(tareas_filtradas) == 0:
                try:
                    empty_state = driver.find_element(By.CSS_SELECTOR, '.empty-state')
                    assert empty_state.is_displayed(), f"Estado vacío no mostrado para {nombre_filtro}"
                    print(f" Estado vacío mostrado correctamente para {nombre_filtro}")
                except NoSuchElementException:
                    print(f" No se encontró estado vacío para {nombre_filtro}")

        print("🔹 Paso 9: Volviendo al filtro 'Todas' y verificando información de tareas...")
        btn_todas = driver.find_element(By.CSS_SELECTOR, 'ion-segment-button[value="todas"]')
        driver.execute_script("arguments[0].click();", btn_todas)
        time.sleep(2)
        
        # Verificar información detallada de una tarea (si existe)
        tareas_finales = driver.find_elements(By.CSS_SELECTOR, '.tarea-card')
        if len(tareas_finales) > 0:
            primera_tarea = tareas_finales[0]
            
           
            try:
                titulo = primera_tarea.find_element(By.TAG_NAME, 'h2').text
                print(f" Primera tarea: {titulo}")
                
             
                chips = primera_tarea.find_elements(By.CSS_SELECTOR, 'ion-chip')
                for chip in chips:
                    print(f" Badge: {chip.text}")
                
                # Verificar metadatos
                meta_items = primera_tarea.find_elements(By.CSS_SELECTOR, '.meta-item')
                for meta in meta_items:
                    print(f"ℹ Meta: {meta.text}")
                    
            except Exception as e:
                print(f"⚠️ No se pudo obtener información detallada de la tarea: {e}")

        print("🔹 Paso 10: Tomando captura final...")
        driver.save_screenshot("capturas/ver_tareas_final.png")

       
        print(f" Resumen: Total={count_todas}, Pendientes={count_pendientes}, En Progreso={count_progreso}, Completadas={count_completadas}")

    except Exception as e:
       
        driver.save_screenshot("capturas/ver_tareas_error.png")
        raise

def test_verificar_detalles_tarea(driver):
    """Test adicional para verificar detalles específicos de una tarea"""
    wait = WebDriverWait(driver, 10)
    
    try:
        print("🔹 Iniciando verificación de detalles de tarea...")
        driver.get("http://localhost:8101/login")
        time.sleep(2)

        
        email_field = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'ion-input[formcontrolname="email"] input')))
        email_field.send_keys("soyika3935@misehub.com")
        password_field = driver.find_element(By.CSS_SELECTOR, 'ion-input[formcontrolname="password"] input')
        password_field.send_keys("12121212")
        btn_login = driver.find_element(By.CSS_SELECTOR, 'ion-button[type="submit"]')
        driver.execute_script("arguments[0].click();", btn_login)
        time.sleep(3)

        # Buscar una tarea específica
        tareas = driver.find_elements(By.CSS_SELECTOR, '.tarea-card')
        if len(tareas) > 0:
            primera_tarea = tareas[0]
            
            print("🔹 Verificando estructura de la tarea...")
            
           
            tarea_header = primera_tarea.find_element(By.CSS_SELECTOR, '.tarea-header')
            assert tarea_header.is_displayed()
            
           
            btn_opciones = primera_tarea.find_element(By.CSS_SELECTOR, 'ion-button[color="medium"]')
            assert btn_opciones.is_displayed()
            
          
            acciones_rapidas = primera_tarea.find_element(By.CSS_SELECTOR, '.acciones-rapidas')
            assert acciones_rapidas.is_displayed()
            
            botones_accion = acciones_rapidas.find_elements(By.CSS_SELECTOR, 'ion-button')
            print(f"= Encontrados {len(botones_accion)} botones de acción rápida")
            
           
            driver.save_screenshot("capturas/detalle_tarea.png")
            
        print("Verificación de detalles completada!")
        
    except Exception as e:
        print(f" Error en verificación de detalles: {str(e)}")
        driver.save_screenshot("capturas/detalle_tarea_error.png")
        raise