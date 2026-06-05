from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Edge()

driver.get("https://automationexercise.com/login")
driver.maximize_window()

time.sleep(2)

driver.find_element(
    By.NAME,
    "email"
).send_keys("falso@test.com")

driver.find_element(
    By.NAME,
    "password"
).send_keys("123456")

driver.find_element(
    By.XPATH,
    "//button[@data-qa='login-button']"
).click()

time.sleep(2)

mensaje = driver.find_element(
    By.XPATH,
    "//p[contains(text(),'incorrect')]"
)

# ASSERT 1
assert mensaje.is_displayed()

# ASSERT 2
assert "incorrect" in mensaje.text

driver.save_screenshot("ejercicio1_login_incorrecto.png")

print("Ejercicio 1 aprobado")

time.sleep(3)
driver.quit()