import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

#serv_obj = Service("/Users/nagellam/Documents/chromedriver-mac-arm64 2/chromedriver")
#driver = webdriver.Chrome(service = serv_obj)


driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice/")
#driver.find_element(By.CLASS_NAME, "nav-link")
#driver.find_element(By.LINK_TEXT, "Shop")
driver.maximize_window()
driver.implicity_wait(5)

##Click the checkout button
driver.find_element(By.CSS_SELECTOR, "button[class= 'btn btn-success']").click()

driver.find_element(By.ID, "country").send_keys("ind")
wait = WebDriverWait(driver,10)
wait.until(expected_conditions.presence_of_element_located((By.LINK_TEXT,"India")))
driver.find_element(By.LINK_TEXT,"India").click()
#click checkbox
driver.find_element(By.XPATH,"//div[@class = 'checkbox checkbox-primary']").click()
#click Purchase button
driver.find_element(By.XPATH, "//input[@class='btn btn-success btn-lg']").click()

successText = driver.find_element(By.CLASS_NAME, 'alert-success').text
assert "Success! Thank you!" in successText


time.sleep(5)



