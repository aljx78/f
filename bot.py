from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time

# Chrome driver başlat
driver = webdriver.Chrome()

# HTML formunun yolu
driver.get("file:///C:/Users/senin_kullanici_adin/Desktop/form.html")  # Yolunu düzenle

# Bot verileri
users = [
    {"username": "botuser1", "email": "bot1@example.com", "password": "123456"},
    {"username": "botuser2", "email": "bot2@example.com", "password": "abcdef"},
    {"username": "botuser3", "email": "bot3@example.com", "password": "qwerty"}
]

# Her kullanıcı için formu doldur
for user in users:
    driver.find_element(By.ID, "username").clear()
    driver.find_element(By.ID, "username").send_keys(user["username"])
    
    driver.find_element(By.ID, "email").clear()
    driver.find_element(By.ID, "email").send_keys(user["email"])
    
    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys(user["password"])
    
    driver.find_element(By.TAG_NAME, "button").click()
    
    print(f"{user['username']} kaydı tamamlandı.")
    time.sleep(2)  # Bekle ve devam et

# Tarayıcıyı kapat
driver.quit()
