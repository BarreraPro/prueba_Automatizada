import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()
@pytest.mark.order(1)
def test_login_happy(driver):
    driver.get("http://localhost:8101/login")
    time.sleep(2)

    driver.find_element(By.CSS_SELECTOR, 'ion-input[formcontrolname="email"] input').send_keys("soyika3935@misehub.com")
    driver.find_element(By.CSS_SELECTOR, 'ion-input[formcontrolname="password"] input').send_keys("12121212")
    time.sleep(1)
    button = driver.find_element(By.CSS_SELECTOR, 'ion-button[type="submit"]')
    driver.execute_script("arguments[0].click();", button)
    time.sleep(3)

    assert "Tareas" in driver.page_source
    driver.save_screenshot("capturas/login_ok.png")
