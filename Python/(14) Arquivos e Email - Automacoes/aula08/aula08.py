# Aula08 - E-mails com HTML e anexos
import smtplib, os
from dotenv import load_dotenv
from email.message import EmailMessage
import mimetypes
from pathlib import Path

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
   mensagem.set_content(
      "Olá,\n"
      "Seu leitor de e-mail não suporta visualização em HTML.\n"
      "A rotina de faturamento foi concluída com sucesso. ✅"
   )

   corpo_html = """\
      <!DOCTYPE html>
      <html>
         <body style="font-family: Arial, sans-serif; color: #333; line-height: 1.6;">
            <h2 style="color: #2b5797;">Execução Concluída</h2>
            <p>Abaixo estão os indicadores consolidados do dia:</p>
            <table style="border-collapse: collapse; width: 100%; max-width: 400px;">
                  <tr style="background-color: #f2f2f2;">
                     <td style="padding: 8px; border: 1px solid #ddd;"><strong>Registros Processados:</strong></td>
                     <td style="padding: 8px; border: 1px solid #ddd;">1.420</td>
                  </tr>
                  <tr>
                     <td style="padding: 8px; border: 1px solid #ddd;"><strong>Status:</strong></td>
                     <td style="padding: 8px; border: 1px solid #ddd; color: green;"><strong>100% Sucesso</strong></td>
                  </tr>
            </table>
            <p style="margin-top: 20px; font-size: 12px; color: #777;">
                  Este é um e-mail automático. Por favor, não responda.
            </p>
         </body>
      </html>
      """

   mensagem.add_alternative(corpo_html, subtype='html')

   caminho_anexo = Path('documentos/exemplo.pdf')

   if not caminho_anexo.exists():
      print(f"Anexo não encontrado: {caminho_anexo}")
      exit()

   conteudo_binario = caminho_anexo.read_bytes()
   tipo_mine, _ = mimetypes.guess_type(caminho_anexo)
   tipomine = tipo_mine or 'application/octet-stream'
   tipo_principal, subtipo = tipomine.split('/', 1)

   mensagem.add_attachment(
      conteudo_binario, 
      maintype=tipo_principal, 
      subtype=subtipo, 
      filename=caminho_anexo.name
   )

   # Caso usar a porta 465, ja e criptografada
   with smtplib.SMTP_SSL(SERVIDOR_SMTP, PORTA_SMTP) as servidor:
      servidor.login(EMAIL_REMETENTE, SENHA_APP)
      servidor.send_message(mensagem)