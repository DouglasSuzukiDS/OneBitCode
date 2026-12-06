import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def demonstrar_troca_de_contextos():
   driver = webdriver.Chrome()
   wait = WebDriverWait(driver, 10)

   try:
      driver.maximize_window()

      # ======================================================================
      # 1. MANIPULAÇÃO DE ALERTAS NATIVOS (JS ALERTS)
      # ======================================================================
      print("\n--- [1/3] Testando Alertas JavaScript ---")
      driver.get('https://the-internet.herokuapp.com/javascript_alerts')

      # Dispara o Prompt JS
      botao_prompt = driver.find_element(By.XPATH, "//button[text()='Click for JS Prompt']")
      botao_prompt.click()

      # Aguarda, digita e confirma o alerta
      alerta = wait.until(EC.alert_is_present())
      print(f"Mensagem do prompt: {alerta.text}")
      alerta.send_keys("Automação Selenium 4")
      alerta.accept()

      resultado = driver.find_element(By.ID, "result").text
      print(f"Resultado no DOM: {resultado}")

      # ======================================================================
      # 2. MANIPULAÇÃO DE iFRAMES
      # ======================================================================
      print("\n--- [2/3] Testando iFrames ---")
      driver.get('https://the-internet.herokuapp.com/iframe')

      # Entra no iFrame com espera explícita
      wait.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "mce_0_ifr")))

      # Limpa e digita no editor rico (Rich Text)
      campo_editor = driver.find_element(By.ID, "tinymce")
      print(campo_editor.get_attribute("class"))

      # Retorna para a página principal
      driver.switch_to.default_content()

      # Valida que voltamos ao DOM raiz lendo o título da página
      titulo_pagina = driver.find_element(By.TAG_NAME, "h3").text
      print(f"✓ Foco restaurado para a página raiz: '{titulo_pagina}'")

      # ======================================================================
      # 3. MANIPULAÇÃO DE MÚLTIPLAS JANELAS E ABAS
      # ======================================================================
      print("\n--- [3/3] Testando Múltiplas Janelas/Abas ---")
      driver.get('https://the-internet.herokuapp.com/windows')
      aba_principal = driver.current_window_handle

      # Clica no link que abre uma nova aba
      driver.find_element(By.LINK_TEXT, "Click Here").click()

      # Aguarda a abertura da segunda aba
      wait.until(EC.number_of_windows_to_be(2))

      # Alterna para a aba recém-aberta
      for handle in driver.window_handles:
         if handle != aba_principal:
               driver.switch_to.window(handle)
               break

      print(f"✓ Foco transferido para a nova aba (URL: {driver.current_url})")
      texto_nova_aba = driver.find_element(By.TAG_NAME, "h3").text
      print(f"Conteúdo da nova aba: '{texto_nova_aba}'")

      # Fecha a aba secundária e retorna o foco
      driver.close()
      driver.switch_to.window(aba_principal)
      print("✓ Aba secundária fechada. Foco reestabelecido na aba principal.")

   finally:
      driver.quit()
      print("\nSessão do WebDriver finalizada com sucesso.")

if __name__ == "__main__":
   demonstrar_troca_de_contextos()