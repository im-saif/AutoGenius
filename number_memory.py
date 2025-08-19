from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

score = 0

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://humanbenchmark.com/tests/number-memory")

start = driver.find_element(By.XPATH, '//*[@id="root"]/div/div[4]/div[1]/div/div/div/div[3]/button')
time.sleep(2)
start.click()

while True:
    if score == 25:
        print("Sorry, I am currently capped at 25 digits only!")
        break
    num = driver.find_element(By.CSS_SELECTOR, ".big-number").text
    time.sleep(int(3 + score * 0.75))
    type_in = driver.find_element(By.CSS_SELECTOR, 'input[pattern="[0-9]*"]')
    type_in.send_keys(num)
    time.sleep(1)
    type_in.send_keys(Keys.ENTER, Keys.ENTER)
    time.sleep(1)
    score += 1
