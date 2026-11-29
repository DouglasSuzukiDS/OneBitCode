# 🤖 Creator Bot — Entrega VIP

Automação em Python que organiza os materiais de uma produção, cria um pacote `.zip` e envia uma newsletter por e-mail com os arquivos anexados.

> 📚 **Projeto desenvolvido como atividade do curso de Python da [OneBitCode](https://onebitcode.com/).**

## ✨ O que o projeto faz

1. 🔎 Verifica os arquivos na pasta `producao/`, considerando arquivos não vazios com extensão `.png`, `.jpg`, `.mp3`, `.txt` ou `.pdf`.
2. 📦 Cria um arquivo compactado com os materiais válidos em `pacotes_zip/`.
3. 🗃️ Move os arquivos originais para uma pasta datada dentro de `entregues/`.
4. 📧 Envia um e-mail em HTML com a data, a quantidade de arquivos e o `.zip` anexado.

## 🗂️ Estrutura do projeto

```text
creator_bot/
├── main.py             # Fluxo principal da automação
├── description.py      # Descrição e requisitos da atividade
├── requirements.txt    # Dependências do projeto
├── .envExample         # Exemplo de configuração do e-mail
├── producao/           # Arquivos que serão processados
├── pacotes_zip/        # Pacotes .zip gerados
├── entregues/          # Histórico dos arquivos processados
└── utils/              # Configuração, e-mail, HTML e funções auxiliares
```

## 🚀 Como executar

**Requisitos:** Python instalado e uma conta de e-mail configurada para envio via SMTP.

1. Crie e ative um ambiente virtual:

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

2. Instale as dependências:

   ```powershell
   pip install -r requirements.txt
   ```

3. Crie seu arquivo `.env` a partir do exemplo:

   ```powershell
   Copy-Item .envExample .env
   ```

4. Preencha no `.env` os dados do servidor SMTP, o e-mail remetente, a senha e o destinatário. Para Gmail, use uma **senha de app** com a verificação em duas etapas ativada.

5. Coloque os arquivos desejados em `producao/` e execute:

   ```powershell
   python main.py
   ```

> ⚠️ A execução processa os arquivos da pasta, move os originais e tenta enviar um e-mail. Confira a configuração e o conteúdo de `producao/` antes de iniciar.

## 🧰 Tecnologias e conceitos

Python, `pathlib`, `shutil`, `zipfile`, `smtplib`, `EmailMessage`, variáveis de ambiente e HTML para e-mail.
