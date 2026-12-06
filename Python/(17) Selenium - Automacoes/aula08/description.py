'''​Sua missão é desenvolver um script com Selenium que acesse um e-commerce de testes, autentique-se como usuário padrão, organize a vitrine pelo menor preço, selecione todos os itens abaixo de um teto orçamentário, envie-os ao carrinho e exporte a relação dos produtos comprados para um arquivo CSV estruturado.

Dados e Variáveis Fornecidas
Copie as definições iniciais abaixo para o seu arquivo main.py:

from pathlib import Path

# Configurações do ambiente de teste
   URL_LOJA = "https://www.saucedemo.com/"
   USUARIO = "standard_user"
   SENHA = "secret_sauce"

# Regra de negócio: teto máximo para compra automática (em dólares)
   VALOR_TETO = 15.00

# Diretório de gravação do relatório
   PASTA_SAIDA = Path.cwd() / "saida"

O que o Script Precisa Fazer (Passo a Passo)
Passo 1: Autenticação Segura (Formulários e Localizadores)
   - Inicie o navegador Chrome e maximize a janela.
   - Acesse URL_LOJA.
   - Localize os campos de usuário, senha e o botão de login utilizando By.ID ou By.CSS_SELECTOR.
   - Preencha as credenciais fornecidas e submeta o formulário.

Passo 2: Sincronização e Reordenação (WebDriverWait e Select)
   - Aguarde com WebDriverWait até que o contêiner de produtos (.inventory_list) esteja visível na tela.
   - Localize a tag <select class="product_sort_container">.
   - Utilize a classe Select do Selenium para ordenar a vitrine pela opção "Price (low to high)".

Passo 3: Busca Escopada e Decisão de Compra
   - Colete todos os cards de produtos.
   - Itere sobre cada card executando buscas escopadas (buscando a partir da variável do card, não do driver):
   - Extraia o nome do item
   - Extraia o texto do preço, remova o símbolo $ e converta o valor para float.
   - Regra de decisão: Se o preço for menor ou igual a VALOR_TETO:
   - Clique no botão de compra daquele card específico.
   - Guarde o nome e o preço do item em uma lista de compras.

Passo 4: Verificação no Carrinho e Exportação (CSV)
   - Clique no link do carrinho no topo da página.
   - Aguarde a lista do carrinho carregar (.cart_list).
   - Crie a pasta PASTA_SAIDA caso não exista e exporte os itens comprados para saida/produtos_comprados.csv contendo as colunas: nome_produto e preco.

Critérios de Validação
   Ao rodar o script com python main.py:
      - O login é realizado sem erros de sincronização.
      - O catálogo é reordenado e apenas os produtos de até $15.00 recebem o clique de adicionar ao carrinho.
      - O carrinho exibe exatamente os produtos selecionados.
      - O arquivo saida/produtos_comprados.csv é gerado com os nomes e valores corretos.
'''