# Aula06 - Lendo PDF's
from pathlib import Path
from pypdf import PdfReader
import pdfplumber

caminho_pdf = Path.cwd() / 'pdfs' / 'documento_inicial.pdf'

if not caminho_pdf.exists():
   print(f"Arquivo não encontrado: {caminho_pdf}")
   exit()

leitor = PdfReader(caminho_pdf)
texto_completo = []

for numero_pagina, pagina in enumerate(leitor.pages, start=1):
   texto = pagina.extract_text()
   if not texto:
      continue

   print(f'--- Página {numero_pagina} ---')
   print(texto[:200])
   texto_completo.append(texto)


with pdfplumber.open(caminho_pdf) as pdf:
   primeira_pagina = pdf.pages[0]

   texto_formatado = primeira_pagina.extract_text(layout=True)

   print(texto_formatado)