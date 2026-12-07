# Aula08 - Resolução: Robô de compras automáticas
import csv
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.action_chains import ActionChains

# Configurações do ambiente de teste
URL_LOJA = 'https://www.saucedemo.com/'
USUARIO = 'standard_user'
SENHA = 'secret_sauce'

# Regra de negócio: teto máximo para compra automática (em dólares)
VALOR_TETO = 15.00

# Diretório de gravação do relatório
PASTA_SAIDA = Path.cwd() / 'saida'

# Driver para uso global
driver: webdriver.Chrome | None = None
wait: WebDriverWait | None = None

# Lista de produtos
items_list = []

def initialize_drive() -> webdriver.Chrome:
   options = webdriver.ChromeOptions()
   options.add_experimental_option("detach", True)

   driver = webdriver.Chrome(options=options)
   driver.maximize_window()

   wait = WebDriverWait(
      driver,
      timeout=10,
      poll_frequency=0.5,
      ignored_exceptions=[StaleElementReferenceException]
   )

   return driver, wait

'''Passo 1: Autenticação Segura (Formulários e Localizadores)
   - Inicie o navegador Chrome e maximize a janela.
   - Acesse URL_LOJA.
   - Localize os campos de usuário, senha e o botão de login utilizando By.ID ou By.CSS_SELECTOR.
   - Preencha as credenciais fornecidas e submeta o formulário.'''
def login() -> None:
   driver.get(URL_LOJA)

   email_input = driver.find_element(By.ID, 'user-name')
   password_input = driver.find_element(By.ID, 'password')
   login_button = driver.find_element(By.ID, 'login-button')

   print('🔒 Realizando login ...')

   email_input.send_keys(USUARIO)
   password_input.send_keys(SENHA)
   login_button.click()
   # ActionChains(driver).move_to_element(login_button).pause(3).click().perform() # => Espera um pouco para clicar no botao

   print('🔓 Login realizado. \n')

   filter_products()

'''Passo 2: Sincronização e Reordenação (WebDriverWait e Select)
   - Aguarde com WebDriverWait até que o contêiner de produtos (.inventory_list) esteja visível na tela.
   - Localize a tag <select class="product_sort_container">.
   - Utilize a classe Select do Selenium para ordenar a vitrine pela opção "Price (low to high)".'''
def filter_products() -> None:
   print('🔎 Inicializando a filtragem.')

   select = driver.find_element(By.CSS_SELECTOR, 'select.product_sort_container')
   dropdown = Select(select)
   dropdown.select_by_visible_text('Price (low to high)')

   print('🎉 Filtragem concluida.\n')

   selected_items()

'''Passo 3: Busca Escopada e Decisão de Compra
   - Colete todos os cards de produtos.
   - Itere sobre cada card executando buscas escopadas (buscando a partir da variável do card, não do driver):
   - Extraia o nome do item
   - Extraia o texto do preço, remova o símbolo $ e converta o valor para float.
   - Regra de decisão: Se o preço for menor ou igual a VALOR_TETO:
   - Clique no botão de compra daquele card específico.
   - Guarde o nome e o preço do item em uma lista de compras.
'''
def selected_items() -> None:
   print(f'🎯 Selecionando produtos de ate {VALOR_TETO} para adicionar no carrinho ...')

   inventory_items = wait.until(EC.visibility_of_all_elements_located((By.CLASS_NAME, 'inventory_item')))

   for item in inventory_items:
      item_price = item.find_element(By.CLASS_NAME, 'inventory_item_price').text.replace('$', '')

      if float(item_price) <= VALOR_TETO:
         item_name = item.find_element(By.CLASS_NAME, 'inventory_item_name').text

         items_list.append({
            'item_name': item_name,
            'item_price': item_price
         })

         add_button = item.find_element(By.TAG_NAME, 'button')
         add_button.click()

   print(f'🛒 Produtos adicionado no carrinho. Indo para o carrinho.\n')

   navigate_to_cart()

'''Passo 4: Verificação no Carrinho e Exportação (CSV)
   - Clique no link do carrinho no topo da página.
   - Aguarde a lista do carrinho carregar (.cart_list).
   - Crie a pasta PASTA_SAIDA caso não exista e exporte os itens comprados para saida/produtos_comprados.csv contendo as colunas: nome_produto e preco.'''
def navigate_to_cart() -> None:
   cart_button = driver.find_element(By.CLASS_NAME, 'shopping_cart_link')
   cart_button.click()

   print('🔄 Carregando carrinho ...')
   
   wait.until(EC.visibility_of_all_elements_located((By.CLASS_NAME, 'cart_list')))

   print('✅ Carrinho Carregado.\n')

   create_csv()

def create_csv():
   PASTA_SAIDA.mkdir(exist_ok=True)

   header = ['nome_produto', 'preco']
   file_csv = PASTA_SAIDA / 'produtos_comprados.csv'

   print('⏳ Gerando CSV ...')
   with open(file_csv, 'w', newline='', encoding='utf-8') as file:
      writer = csv.DictWriter(file, fieldnames=header)
      writer.writeheader()

      for item in items_list:
         writer.writerow({
            'nome_produto': item['item_name'], 
            'preco': item['item_price']
         })

   print('✅ Arquivo CSV gerado.\n')

if __name__ == '__main__':
   driver, wait = initialize_drive()

   print('🤖 Iniciando automacao. 🤖\n')
   login()
   print('🤖 Automacao concluida. 🤖')