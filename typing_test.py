from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException
import time

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://humanbenchmark.com/tests/typing")
time.sleep(2)
while True:
    try:
        curr_letter = driver.find_element(By.CLASS_NAME, "current")
        if not curr_letter.text:
            driver.find_element(By.XPATH, '//*[@id="root"]/div/div[4]/div[1]/div/div[2]/div').send_keys(Keys.SPACE)
        else:
            driver.find_element(By.XPATH, '//*[@id="root"]/div/div[4]/div[1]/div/div[2]/div').send_keys(curr_letter.text)
    except NoSuchElementException:
        break

