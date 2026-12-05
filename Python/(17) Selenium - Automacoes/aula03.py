# Aula03 - Interações com Formulários e Teclado
import time, sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from pathlib import Path

driver = webdriver.Chrome()
# driver.get('https://the-internet.herokuapp.com/login')
driver.maximize_window()

# Input text
'''campo_usuario = driver.find_element(By.ID, 'username')
campo_usuario.send_keys('John Doe')
time.sleep(5)

TECLA_CRTL = Keys.COMMAND if sys.platform == 'darwin' else Keys.CONTROL
campo_usuario.send_keys(TECLA_CRTL, 'a')  # Seleciona todo o texto
campo_usuario.send_keys(Keys.BACKSPACE)  

campo_usuario.send_keys('James Carter')

time.sleep(5)'''

'''campo_usuario.send_keys('tomsmith')
time.sleep(5)
campo_usuario.send_keys(Keys.TAB, 'SuperSecretPassword!', Keys.ENTER)
time.sleep(5)'''

# Checkboxe
'''driver.get('https://the-internet.herokuapp.com/checkboxes')

checkbox = driver.find_element(By.CSS_SELECTOR, '#checkboxes > input:nth-child(1)')
print(f'Esta marcado? {checkbox.is_selected()}')

time.sleep(2)
checkbox.click()
time.sleep(2)'''

# Select
'''driver.get('https://the-internet.herokuapp.com/dropdown')
select = driver.find_element(By.CSS_SELECTOR, '#dropdown')
dropdown = Select(select)
time.sleep(3)

# dropdown.select_by_visible_text('Option 2')
# dropdown.select_by_value('1')
dropdown.select_by_index(2)
opcao_selecionada = dropdown.first_selected_option.text

time.sleep(3)'''

# Upload
driver.get('https://the-internet.herokuapp.com/upload')
caminho_anexo = Path.cwd() / 'aula03.py'
input_upload = driver.find_element(By.CSS_SELECTOR, '#file-upload')

time.sleep(3)
input_upload.send_keys(str(caminho_anexo.resolve()))
time.sleep(3)
