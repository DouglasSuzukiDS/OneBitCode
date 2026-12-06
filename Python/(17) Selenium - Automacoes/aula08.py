# Aula08 - Resolução: Robô de compras automáticas
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

# Configurações do ambiente de teste
URL_LOJA = 'https://www.saucedemo.com/'
USUARIO = 'standard_user'
SENHA = 'secret_sauce'

# Regra de negócio: teto máximo para compra automática (em dólares)
VALOR_TETO = 15.00

# Diretório de gravação do relatório
PASTA_SAIDA = Path.cwd() / 'saida'

def create_csv():
   header = ['nome_produto', 'preco']
   file_csv = PASTA_SAIDA / 'file.csv'

   with open(file_csv, 'w', encoding='utf-8') as file:
      file.write(header)

if __name__ == '__main__':
   pass