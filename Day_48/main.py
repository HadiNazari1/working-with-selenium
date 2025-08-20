from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# Fix path issue (raw string)
chrome_driver_path = r"C:\Developers\chromedriver.exe"

# Use Service object
service = Service(chrome_driver_path)

driver = webdriver.Chrome(service=service)
driver.get("https://www.python.org/")
event_time = driver.find_elements(By.CSS_SELECTOR, ".event-widget time")
event_name=driver.find_elements(By.CSS_SELECTOR,".event-widget li a")
events={}
for n in range(len(event_time)):
    events[n]={
        "Time": event_time[n].text,
        "Name": event_name[n].text
    }
print(events)
driver.quit()
