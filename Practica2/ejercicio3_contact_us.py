from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Edge()

driver.get("https://automationexercise.com/contact_us")

driver.maximize_window()

time.sleep(2)

driver.find_element(
    By.NAME,
    "name"
).send_keys("Mauricio")

driver.find_element(
    By.NAME,
    "email"
).send_keys("mauricio@test.com")

driver.find_element(
    By.NAME,
    "subject"
).send_keys("Prueba Selenium")

driver.find_element(
    By.ID,
    "message"
).send_keys(
    "Este es un mensaje de prueba para Selenium WebDriver."
)

# ASSERT 1
titulo = driver.find_element(
    By.XPATH,
    "//h2[contains(text(),'Get In Touch')]"
)

assert titulo.is_displayed()

driver.find_element(
    By.NAME,
    "submit"
).click()

time.sleep(2)

# Aceptar alerta del javaaa
driver.switch_to.alert.accept()

time.sleep(3)

# ASSERT 2
mensaje = driver.find_element(
    By.CSS_SELECTOR,
    ".status.alert.alert-success"
)

assert "Success" in mensaje.text

# Captura de pantalla
driver.save_screenshot(
    "ejercicio3_contact_us.png"
)

print("Formulario enviado correctamente")
print(mensaje.text)

time.sleep(5)

driver.quit()