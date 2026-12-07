import csv, time
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

# ==============================================================================
# CONFIGURAÇÕES E DADOS FORNECIDOS
# ==============================================================================
URL_LOJA = "https://www.saucedemo.com"
USUARIO = "standard_user"
SENHA = "secret_sauce"

VALOR_TETO = 15.00
PASTA_SAIDA = Path.cwd() / "saida"

def executar_bot_compras():
   # Inicialização do navegador
   driver = webdriver.Chrome()
   wait = WebDriverWait(driver, timeout=10)

   produtos_comprados = []

   try:
      # ----------------------------------------------------------------------
      # PASSO 1: Autenticação no E-commerce
      # ----------------------------------------------------------------------
      print(f"Acessando: {URL_LOJA}")
      driver.maximize_window()
      driver.get(URL_LOJA)

      # Localiza e preenche as credenciais
      driver.find_element(By.ID, "user-name").send_keys(USUARIO)
      driver.find_element(By.ID, "password").send_keys(SENHA)
      driver.find_element(By.ID, "login-button").click()

      print("✓ Autenticação realizada.")

      # ----------------------------------------------------------------------
      # PASSO 2: Sincronização e Reordenação por Menor Preço
      # ----------------------------------------------------------------------
      # Aguarda a vitrine de produtos ser renderizada na tela
      wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list")))

      # Localiza o menu suspenso nativo 
      select_ordenado = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))

      select_ordenado.select_by_visible_text("Price (low to high)")

      print("✓ Vitrine reordenado: Price (low to high).")

      cards_produtos = driver.find_elements(By.CLASS_NAME, "inventory_item")
      print(f"✓ Total de itens visualizados no catalogo: {len(cards_produtos)}")

      for card in cards_produtos:
         nome = card.find_element(By.CSS_SELECTOR, ".inventory_item_name").text
         texto_preco = card.find_element(By.CLASS_NAME, "inventory_item_price").text
         preco = float(texto_preco.replace("$", "").replace(",", "").strip())

         if preco > VALOR_TETO:
            continue

         botao_adicionar = card.find_element(By.CSS_SELECTOR, "button.btn_inventory")
         botao_adicionar.click()

         produtos_comprados.append({
            "nome_produto": nome, 
            "preco": f'{preco:.2f}'
         })

         print(f" + Adicionado ao carrinho: {nome} (US$ {preco:.2f})")

      driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

      wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "cart_list")))

      print(f"✓ Navegacao para o carrinho concluida. Itens comprados: {len(produtos_comprados)}")

      PASTA_SAIDA.mkdir(parents=True, exist_ok=True)
      arquivo_csv = PASTA_SAIDA / "produtos_comprados.csv"

      with open(arquivo_csv, 'w', newline="", encoding="utf-8") as file:
         colunas = ["nome_produto", "preco"]
         writer = csv.DictWriter(file, fieldnames=colunas)
         writer.writeheader()
         writer.writerows(produtos_comprados)

      print(f"✓ Arquivo CSV gerado: {arquivo_csv.resolve()}")

   except Exception as error:
      print(f"✗ Falha durante o fluxo de automacao: {error}")
   finally:
      driver.quit()
      print("✓ Navegador fechado.")

if __name__ == "__main__":
   executar_bot_compras()