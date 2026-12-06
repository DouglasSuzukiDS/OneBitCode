import csv
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

def extrair_citacoes_paginadas():
   driver = webdriver.Chrome()
   wait = WebDriverWait(driver, 10)

   url_inicial = 'https://quotes.toscrape.com'
   driver.get(url_inicial)
   driver.maximize_window()

   dados_consolidados = []
   numero_pagina = 1

   try:
      while True:
         print(f"Extraindo dados da página {numero_pagina}...")

         # 1. Garante que os cards da página atual estão presentes
         cards = wait.until(
               EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.quote"))
         )

         # Guarda referência do primeiro card para validar a virada de página depois
         primeiro_card_atual = cards[0]

         # 2. Busca escopada dentro de cada card
         for card in cards:
               texto = card.find_element(By.CSS_SELECTOR, "span.text").text.replace('“', '').replace('”', '')
               autor = card.find_element(By.CSS_SELECTOR, "small.author").text

               # Múltiplas tags filhas
               elementos_tags = card.find_elements(By.CSS_SELECTOR, "div.tags a.tag")
               lista_tags = [tag.text for tag in elementos_tags]
               tags_formatadas = ", ".join(lista_tags)

               dados_consolidados.append({
                  "pagina": numero_pagina,
                  "autor": autor,
                  "texto": texto,
                  "tags": tags_formatadas
               })

         # 3. Tratamento da paginação (Botão "Next")
         try:
               botao_proximo = driver.find_element(By.CSS_SELECTOR, "li.next a")
         except NoSuchElementException:
               print("✓ Fim da paginação atingido. Nenhuma página seguinte localizada.")
               break

         # 4. Transição segura: clica e aguarda a destruição da página anterior
         botao_proximo.click()
         wait.until(EC.staleness_of(primeiro_card_atual))
         numero_pagina += 1
   except TimeoutException:
      print("Erro de timeout.")
   finally:
      driver.quit()

   # 5. Exportação dos dados estruturados para CSV
   pasta_saida = Path.cwd() / "saida"
   pasta_saida.mkdir(exist_ok=True)
   arquivo_csv = pasta_saida / "citacoes_consolidadas.csv"

   with open(arquivo_csv, mode="w", newline="", encoding="utf-8") as f:
      colunas = ["pagina", "autor", "texto", "tags"]
      escritor = csv.DictWriter(f, fieldnames=colunas)
      escritor.writeheader()
      escritor.writerows(dados_consolidados)

   print(f"\n✓ Processamento concluído com sucesso!")
   print(f"Total de registros extraídos: {len(dados_consolidados)}")
   print(f"Arquivo gerado em: {arquivo_csv}")

if __name__ == "__main__":
   extrair_citacoes_paginadas()