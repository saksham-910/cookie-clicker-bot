from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

Chrome_options=webdriver.ChromeOptions()
Chrome_options.add_experimental_option("detach", True)

driver=webdriver.Chrome(options=Chrome_options)
driver.get('https://ozh.github.io/cookieclicker/')
time.sleep(3)
language_button=driver.find_element(By.ID , value="langSelect-EN")
language_button.click()

def get_cookie_count():
    cookie_text = driver.find_element(By.ID, "cookies").text
    first_line = cookie_text.split("\n")[0]
    number_part = first_line.split(" cookie")[0]
    number_part = number_part.replace(",", "")
    return int(number_part)

def get_affordable_upgrades():
    cookies = get_cookie_count()
    affordable = []
    
    for i in range(10):
        try:
            price_element = driver.find_element(By.ID, f"productPrice{i}")
            price_text = price_element.text.replace(",", "")
            price = int(price_text)
            
            if price <= cookies:
                affordable.append((i, price))
        except:
            pass
    
    return affordable


def best_affordable_upgrade():
    affordable=get_affordable_upgrades()
    if not affordable:
        return
    best=max(affordable, key=lambda item: item[1])
    product_id=best[0]
    product_element = driver.find_element(By.ID, f"product{product_id}")
    product_element.click()


start_time = time.time()
last_upgrade_check = time.time()

while time.time() - start_time < 300:
    try:
        cookie_button = driver.find_element(By.ID, value='bigCookie')
        cookie_button.click()
    except:
        pass
    
    if time.time() - last_upgrade_check >= 5:
        best_affordable_upgrade()
        last_upgrade_check = time.time()
        
print(f'bot finished, cookie count={get_cookie_count()}')
driver.quit()
 

