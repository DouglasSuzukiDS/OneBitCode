# Aula12 - Resolucao: Newsletter de mídias
import mimetypes, shutil, smtplib, os
from datetime import datetime
from email.message import EmailMessage
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Configucarao e Paramentros
DIRETORIO_BASE = Path(__file__).resolve().parent
PASTA_PRODUCAO = DIRETORIO_BASE / 'producao'
PASTA_ENTREGUES = DIRETORIO_BASE / 'entregues'
PASTA_ZIP = DIRETORIO_BASE / 'pacotes_zip'

EXTENSOES_PERMITIDAS = {'.png', '.jpeg', '.jpg', '.mp3', '.txt', '.pdf'}

SERVIDOR_SMTP = os.getenv('SERVIDOR_SMTP')
PORTA_SMTP = os.getenv('PORTA_SMTP')
EMAIL_REMETENTE = os.getenv('EMAIL_REMETENTE')
SENHA_APP = os.getenv('SENHA_APP')
EMAIL_DESTINATARIO = os.getenv('EMAIL_DESTINATARIO')

# Fluxo da automacao

def executar_automacao():
   print('--- [1/4] Inicializando diretorios e escaneando arquivos ---')
   
   PASTA_PRODUCAO.mkdir(exist_ok=True)
   PASTA_ENTREGUES.mkdir(exist_ok=True)
   PASTA_ZIP.mkdir(exist_ok=True)

   arquivos_validos: list[Path] = []
   tamanho_total_bytes = 0

   for arquivo in PASTA_PRODUCAO.iterdir():
      if not arquivo.is_file() or not arquivo.suffix.lower() in EXTENSOES_PERMITIDAS:
         continue

      tamanho = arquivo.stat().st_size

      if tamanho <= 0:
         arquivo.unlink(missing_ok=True)
         print(f'⚠️ Arquivo deescartado (0 bytes): {arquivo.name}')
         continue

      arquivos_validos.append(arquivo)
      tamanho_total_bytes += tamanho

   if not arquivos_validos:
      print('Nenhum arquivo valido encontrado em "producao/". Execucao encerrada.')
      return 

   tamanho_mb = tamanho_total_bytes / 1024 / 1024
   print(f'Arquivos validos: {len(arquivos_validos)} | Tamanho total: {tamanho_mb:.2f} MB')

   data_atual = datetime.now()
   nome_zip = f'drop_vip_{data_atual:%Y_%m_%d}.zip'
   caminho_zip = PASTA_ZIP / nome_zip

   print(f'\n--- [2/4] Criando pacote campactado: {nome_zip} ---')

   shutil.make_archive(
      base_name = str(caminho_zip.with_suffix('')),
      format = 'zip',
      root_dir = PASTA_PRODUCAO
   )

   print(f'\n--- [3/4] Movendo originais para a pasta "entregues/" ---')

   for arquivo in arquivos_validos:
      destino = PASTA_ENTREGUES / arquivo.name
      shutil.move(arquivo, destino)
      print(f' -> Movido: {arquivo.name}')

   print(f'\n--- [4/4] Enviando e-mail de entrega VIP ---')
   data_formatada = data_atual.strftime('%d/%m/%Y')

   mensagem = EmailMessage()
   mensagem['Subject'] = f'🚀 Drop de Conteúdo Liberado! Conteudos exclusivos de {data_formatada}'
   mensagem['From'] = EMAIL_REMETENTE
   mensagem['To'] = EMAIL_DESTINATARIO

   #Fallback em texto puro (leitores simples de tela)
   mensagem.set_content(
      f'Fala, comunidade!\n\n'
      f'Os materiais do dia {data_formatada} foram liberados.\n'
      f'Total de itens empacotados: {len(arquivos_validos)}.\n\n'
      f'O pacote .zip está em anexo a este e-mail!'
   )

   # Template HTML estético (Dark Mode)
   corpo_html = """\
      <!DOCTYPE html>
      <html lang="pt-BR">
      <head>
      <meta charset="UTF-8">
      </head>
      <body style="margin: 0; padding: 24px 12px; background-color: #0b0f19; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; color: #f1f5f9;">
      <table align="center" border="0" cellpadding="0" cellspacing="0" width="100%" style="max-width: 540px; background-color: #111827; border-radius: 12px; overflow: hidden; border: 1px solid #1f2937;">
         <tr>
            <td style="padding: 32px 24px; text-align: center; background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);">
            <div style="font-size: 36px; line-height: 1; margin-bottom: 12px;">🚀</div>
            <h1 style="margin: 0; font-size: 22px; font-weight: 800; color: #ffffff; letter-spacing: -0.5px; text-transform: uppercase;">
               Drop de Conteúdo Liberado
            </h1>
            </td>
         </tr>
         <tr>
            <td style="padding: 32px 24px;">
            <p style="margin: 0 0 20px 0; font-size: 15px; line-height: 1.6; color: #cbd5e1;">
               Fala, comunidade! Os materiais da gravação de hoje já foram finalizados, auditados e empacotados com sucesso.
            </p>
            <table border="0" cellpadding="0" cellspacing="0" width="100%" style="background-color: #0b0f19; border: 1px solid #1f2937; border-radius: 8px; margin-bottom: 24px;">
               <tr>
                  <td style="padding: 16px; text-align: center; border-right: 1px solid #1f2937; width: 50%;">
                  <span style="display: block; font-size: 11px; text-transform: uppercase; color: #94a3b8; font-weight: 700; letter-spacing: 0.5px;">Data do Drop</span>
                  <strong style="font-size: 15px; color: #38bdf8;">{data_drop}</strong>
                  </td>
                  <td style="padding: 16px; text-align: center; width: 50%;">
                  <span style="display: block; font-size: 11px; text-transform: uppercase; color: #94a3b8; font-weight: 700; letter-spacing: 0.5px;">Arquivos Inclusos</span>
                  <strong style="font-size: 15px; color: #4ade80;">{total_arquivos} itens</strong>
                  </td>
               </tr>
            </table>
            <p style="margin: 0 0 12px 0; font-size: 14px; line-height: 1.6; color: #94a3b8;">
               O pacote completo com áudios, artes e anotações segue <strong>em anexo a este e-mail</strong> no formato compactado (<code>.zip</code>).
            </p>
            <p style="margin: 0; font-size: 14px; line-height: 1.6; color: #cbd5e1;">
               Obrigado por apoiar a produção independente de conteúdo! 🔥
            </p>
            </td>
         </tr>
         <tr>
            <td style="padding: 16px 24px; background-color: #080c14; text-align: center; border-top: 1px solid #1f2937;">
            <span style="font-size: 12px; color: #64748b;">
               Bot Automático de Distribuição • VIP Creator Feed
            </span>
            </td>
         </tr>
      </table>
      </body>
      </html>
      """.format(
            data_drop=data_formatada,
            total_arquivos=len(arquivos_validos)
         )

   mensagem.add_alternative(corpo_html, subtype='html')

   conteudo_binario = caminho_zip.read_bytes()
   tipo_mime, _ = mimetypes.guess_type(caminho_zip)
   tipo_mine = tipo_mime or 'application/zip'   
   tipo_principal, subtipo = tipo_mine.split('/', 1)

   mensagem.add_attachment(
      conteudo_binario,
      maintype = tipo_principal,
      subtype = subtipo,
      filename = caminho_zip.name
   )

   with smtplib.SMTP_SSL(SERVIDOR_SMTP, PORTA_SMTP) as servidor:
      servidor.login(EMAIL_REMETENTE, SENHA_APP)
      servidor.send_message(mensagem)

   print(f'\n✅ Automacao concluida" Pacote gerado, arquivos arquivados e e-mail entregue!')
   
executar_automacao()