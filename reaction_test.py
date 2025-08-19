from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException, NoSuchElementException
import time

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://humanbenchmark.com/tests/reactiontime")
time.sleep(2)
driver.find_element(By.XPATH, '//*[@id="root"]/div/div[4]/div[1]/div/div/div/div[2]/div[2]/h2[2]').click()

while True:
    prompt = driver.find_element(By.XPATH, '//*[@id="root"]/div/div[4]/div[1]/div/div/div/h1/div')
    try:
        if prompt.text == 'Click!':
            prompt.click()
            time.sleep(1)
            driver.find_element(By.XPATH, '//*[@id="root"]/div/div[4]/div[1]/div/div/div/h1/div').click()
    except StaleElementReferenceException:
        continue
    except NoSuchElementException:
        break

