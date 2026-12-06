# Aula04 - Utilização em carregamento dinâmico
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException,TimeoutException

'''driver = webdriver.Chrome()
driver.get('')
driver.maximize_window()

wait = WebDriverWait(
   driver, 
   timeout=10,
   poll_frequency=0.5,
   ignored_exceptions=[StaleElementReferenceException]
)

# Aqui realiza a espera de forma dinamica, aguardando o tempo necessario, com no maximo o valor estabeliciado
elemento = wait.until(EC.visibility_of_element_located((By.ID, 'resultado-final')))'''

def executar_automacao_dinamica():
   driver = webdriver.Chrome()

   try:
      driver.maximize_window()

      # Página que simula carregamento tardio com barra de loading (AJAX)
      url = "https://the-internet.herokuapp.com/dynamic_loading/1"
      driver.get(url)

      # Instancia o gerenciador de espera com timeout de 10 segundos
      wait = WebDriverWait(driver, timeout=10, poll_frequency=0.5)

      print("1. Aguardando o botão de inicialização estar clicável...")
      botao_start = wait.until(
         EC.element_to_be_clickable((By.CSS_SELECTOR, "#start button"))
      )
      botao_start.click()
      print("✓ Botão acionado. Processamento assíncrono disparado.")

      print("2. Aguardando o elemento de 'Loading...' desaparecer...")
      # invisibility_of_element_located garante que a barra sumiu antes de tentar ler o dado
      wait.until(
         EC.invisibility_of_element_located((By.ID, "loading"))
      )
      print("✓ Barra de loading finalizada.")

      print("3. Aguardando o texto gerado ficar visível na tela...")
      elemento_texto = wait.until(
         EC.visibility_of_element_located((By.CSS_SELECTOR, "#finish h4"))
      )

      texto_final = elemento_texto.text.strip()
      print(f"✓ Sucesso! Conteúdo extraído dinamicamente: '{texto_final}'")

   except TimeoutException:
      print("❌ Falha operacional: O tempo limite de 10s expirou antes que o elemento carregasse.")

   finally:
      driver.quit()
      print("Sessão do navegador encerrada com segurança.")

if __name__ == "__main__":
   executar_automacao_dinamica()