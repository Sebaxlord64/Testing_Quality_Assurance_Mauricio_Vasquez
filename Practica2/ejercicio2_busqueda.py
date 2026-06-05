from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Edge()

driver.get("https://automationexercise.com/products")

driver.maximize_window()

time.sleep(2)

driver.find_element(
    By.ID,
    "search_product"
).send_keys("Blue Top")

driver.find_element(
    By.ID,
    "submit_search"
).click()

time.sleep(3)

titulo = driver.find_element(
    By.XPATH,
    "//h2[contains(text(),'Searched Products')]"
)

# ASSERT 1
assert titulo.is_displayed()

# ASSERT 2
assert "SEARCHED PRODUCTS" in titulo.text.upper()

driver.save_screenshot("ejercicio2_busqueda.png")

print("Ejercicio 2 aprobado")

time.sleep(3)
driver.quit()