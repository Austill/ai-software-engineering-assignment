from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Replace with actual login page URL
LOGIN_URL = "https://example.com/login"

driver = webdriver.Chrome()
driver.get(LOGIN_URL)

# -----------------------------
# TEST 1 - VALID CREDENTIALS
# -----------------------------
driver.find_element(By.ID, "email").send_keys("valid@example.com")
driver.find_element(By.ID, "password").send_keys("correctpass")
driver.find_element(By.ID, "submit").click()
time.sleep(2)

# Save screenshot
driver.save_screenshot("screenshots/login_success.png")

# -----------------------------
# TEST 2 - INVALID CREDENTIALS
# -----------------------------
driver.get(LOGIN_URL)
driver.find_element(By.ID, "email").send_keys("wrong@example.com")
driver.find_element(By.ID, "password").send_keys("wrongpass")
driver.find_element(By.ID, "submit").click()
time.sleep(2)

# Save screenshot
driver.save_screenshot("screenshots/login_failed.png")

driver.quit()
