# Aula06 - Alternando entre contextos
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
driver.get('https://the-internet.herokuapp.com/javascript_alerts')
wait = WebDriverWait(driver, 10)

'''botao_prompt = driver.find_element(By.XPATH, '//button[text()="Click for JS Prompt"]')
botao_prompt.click()

alerta = wait.until(EC.alert_is_present())
alerta.send_keys('Teste de prompt') # Caso for o prompt
# alerta.dismiss() # Cancela
alerta.accept()

time.sleep(2)

link = driver.find_element(By.XPATH, '*[@id="page-footer"]/div/div/a')
link.click()
time.sleep(3)'''

# Para manipular varias abas
driver.switch_to.new_window('tab') # Abre uma nova aba
time.sleep(5)

aba_original = driver.current_window_handle # Pega a aba original

abas = driver.window_handles # Pega todas as abas abertas

for aba in driver.window_handles:
   if aba != aba_original:
      driver.switch_to.window(aba) # Alterna para a aba aberta
      break

driver.title
driver.close()

driver.switch_to.window(aba_original) # Volta para a aba original