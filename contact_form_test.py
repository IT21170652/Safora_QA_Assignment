from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

print("Starting script...")

driver = webdriver.Chrome()

print("Chrome launched")

driver.get("https://safora.se/en/contact.html")

print("Website opened")

time.sleep(10)

#fill_contactform

driver.find_element(By.ID, "name").send_keys("Dulara Test")
driver.find_element(By.ID, "email").send_keys("dularatest@gmail.com")
driver.find_element(By.ID, "phone").send_keys("0712345678")
driver.find_element(By.ID, "message").send_keys("This is an automated test message created using Selenium.")

print("Form filled successfully")

time.sleep(5)

#click_submitbutton

driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

#print("Submit button clicked")

#time.sleep(10)

#wait for success msg

success=WebDriverWait(driver, 20).until(EC.visibility_of_all_elements_located(By.CLASS_NAME, "swal2-title" ))

print("Submit button clicked")

time.sleep(5)

driver.quit()

print("Test Completed Successfully")