from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
chrome=r"C:\Developers\chromedriver.exe"

service=Service(chrome)

#driver=webdriver.Chrome(service=service)
#driver.get("https://en.wikipedia.org/wiki/Main_Page")

#number_of_article=driver.find_element(By.XPATH,'//*[@id="articlecount"]/ul/li[2]/a[1]').text
#print(number_of_article)


new_site=webdriver.Chrome(service=service)
new_site.get("http://secure-retreat-92358.herokuapp.com")
input_name=new_site.find_element(By.NAME,"fName")
input_name.send_keys("Hadi")

input_last_name=new_site.find_element(By.NAME,"lName")
input_last_name.send_keys("Nazari")

input_email=new_site.find_element(By.NAME,"email")
input_email.send_keys("hadinazari@jbun.ca.kr")

botton=new_site.find_element(By.CSS_SELECTOR,"button.btn")
botton.send_keys(Keys.ENTER)
time.sleep(10)