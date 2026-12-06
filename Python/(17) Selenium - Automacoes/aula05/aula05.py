# Aula05 - Extração de Dados, Paginação e Múltiplos Elementos
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException

driver = webdriver.Chrome()
driver.get('https://quotes.toscrape.com')
driver.maximize_window()

wait = WebDriverWait(
   driver,
   timeout=10,
   poll_frequency=0.5,
   ignored_exceptions=[StaleElementReferenceException]
)

'''citacao = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.quote')))
link = citacao.find_element(By.TAG_NAME, 'a')

print(f'Texto: {link.text.strip()}')
print(f'Href: {link.get_attribute('href')}')'''

citacacoes = wait.until(EC.visibility_of_all_elements_located((By.CSS_SELECTOR, '.quote')))

proxima_pagina = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'li.next a')))


primeira_citacao = citacacoes[0]

print(f'Esta desatualizada? {EC.staleness_of(primeira_citacao)(driver)}')

proxima_pagina.click()

time.sleep(2)

print(f'Esta desatualizada na pagina 2? {EC.staleness_of(primeira_citacao)(driver)}')
