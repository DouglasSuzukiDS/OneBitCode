# Aula02 - Localizadores
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://the-internet.herokuapp.com/login')

campo_email = driver.find_element(By.ID, 'username')
todos_inputs = driver.find_elements(By.TAG_NAME, 'input')

print(F'Total de inputs encontrados: {len(todos_inputs)}')

# 1. Por ID (#) e por Classe (.)
driver.find_element(By.CSS_SELECTOR, "#botao-enviar")
driver.find_element(By.CSS_SELECTOR, ".card-produto.destaque")

# 2. Por atributo customizado ou atributos de teste (data-testid)
driver.find_element(By.CSS_SELECTOR, "input[type='password']")
driver.find_element(By.CSS_SELECTOR, "[data-testid='submit-login']")

# 3. Correspondência parcial de atributos
# Começa com (^)
driver.find_element(By.CSS_SELECTOR, "input[id^='cliente_']")
# Termina com ($)
driver.find_element(By.CSS_SELECTOR, "img[src$='.png']")
# Contém (*)
driver.find_element(By.CSS_SELECTOR, "div[class*='container-fluid']")

# 4. Relação hierárquica (Descendente direto vs. Qualquer descendente)
driver.find_element(By.CSS_SELECTOR, "form > div.campo-nome")  # Filho direto (>)
driver.find_element(By.CSS_SELECTOR, "table td input")         # Qualquer nível abaixo (espaço)