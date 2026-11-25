# Aula07 - Enviando e-mails com Python
import smtplib, os
from dotenv import load_dotenv
from email.message import EmailMessage

load_dotenv()

SERVIDOR_SMTP = 'smtp.gmail.com'
PORTA_SMTP = 465
EMAIL_REMETENTE = os.getenv('EMAIL_USER')
SENHA_APP = os.getenv('EMAIL_PASSWORD')

mensagem = EmailMessage()
mensagem['Subject'] = 'Status da execucao'
mensagem['From'] = EMAIL_REMETENTE
mensagem['To'] = os.getenv('EMAIL_RECIPIENT')
mensagem.set_content('O processo rodou sem interrupções. ✅')

if PORTA_SMTP == 587:
   # Caso usar a porta 587, criptografa depois
   with smtplib.SMTP(SERVIDOR_SMTP, PORTA_SMTP) as servidor:
      servidor.starttls()
      servidor.login(EMAIL_REMETENTE, SENHA_APP)
      servidor.send_message(mensagem)
else:
   # Caso usar a porta 465, ja e criptografada
   with smtplib.SMTP_SSL(SERVIDOR_SMTP, PORTA_SMTP) as servidor:
      servidor.login(EMAIL_REMETENTE, SENHA_APP)
      servidor.send_message(mensagem)