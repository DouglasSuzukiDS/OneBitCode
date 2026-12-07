# 🤖 Automação de compras com Selenium

Projeto desenvolvido como atividade do curso de **[Python da OneBitCode](https://onebitcode.com/)**. O script automatiza um fluxo de compra de demonstração no [SauceDemo](https://www.saucedemo.com/) usando Python e Selenium.

## ✨ O que o projeto faz

- 🌐 Abre o Google Chrome e acessa a loja de demonstração.
- 🔐 Faz login com as credenciais de teste do SauceDemo.
- 💲 Ordena os produtos do menor para o maior preço.
- 🛒 Adiciona ao carrinho os produtos que custam até **US$ 15,00**.
- 📄 Salva os produtos selecionados em um arquivo CSV.
- 🧾 Avança pelo checkout, salva uma captura de tela e baixa o recibo em PDF.

## 🧰 Tecnologias

- 🐍 Python
- 🧪 Selenium WebDriver
- 🌍 Google Chrome

## ✅ Pré-requisitos

- Python 3.10 ou superior.
- Google Chrome instalado.
- Conexão com a internet para acessar o SauceDemo e instalar as dependências.

## 🚀 Como executar

1. Clone ou baixe este repositório e abra a pasta do projeto no terminal.
2. Crie e ative um ambiente virtual (opcional, mas recomendado):

   ```bash
   python -m venv .venv
   ```

   No Windows:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   No macOS ou Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

4. Execute a automação:

   ```bash
   python main.py
   ```

O Selenium gerencia o ChromeDriver automaticamente nas versões compatíveis do Selenium.

## 📁 Arquivos gerados

Após a execução, os arquivos ficam nestas pastas:

| Caminho | Conteúdo |
| --- | --- |
| `saida/produtos_comprados.csv` | Produtos adicionados ao carrinho, com nome e preço |
| `screenshot/` | Captura de tela do checkout, com data e hora no nome |
| `recibos_pdf/` | Recibo em PDF baixado durante a automação |

As pastas são criadas pelo script quando necessário.

## 🔑 Credenciais de demonstração

O projeto utiliza as credenciais públicas de teste do SauceDemo:

- Usuário: `standard_user`
- Senha: `secret_sauce`

Elas são destinadas exclusivamente à loja de demonstração. Não use credenciais pessoais ou de contas reais neste projeto.

## 🎓 Contexto

Esta automação foi criada como exercício prático para aplicar conceitos de Python, Selenium, localização de elementos, espera de carregamento, interação com formulários e geração de arquivos.
