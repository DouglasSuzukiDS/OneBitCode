# Aula07 - Separando e unificando PDF's
from pathlib import Path
from pypdf import PdfReader, PdfWriter

'''caminho_origem = Path('pdfs/relatorio.pdf')
caminho_destino = Path('saida/relatorio_resumido.pdf')

reader = PdfReader(caminho_origem)
writer = PdfWriter()

for indice in range(0, 3):
   if indice >= len(reader.pages):
      break

   pagina = reader.pages[indice]
   writer.add_page(pagina)

caminho_destino.parent.mkdir(parents=True, exist_ok=True)

with open(caminho_destino, 'wb') as f_out:
   writer.write(f_out)'''

# Criando arquivos individuais para cada página do PDF
'''origem = Path('pdfs/relatorio.pdf')
pasta_saida = Path('saida/relatorios_individuais.pdf')
pasta_saida.parent.mkdir(parents=True, exist_ok=True)
reader = PdfReader(origem)

for numero_pagina, pagina in enumerate(reader.pages, start=1):
   writer = PdfWriter()

   writer.add_page(pagina)

   nome_arquivo= pasta_saida / f'nota_pagina_{numero_pagina:03d}.pdf'
   nome_arquivo.parent.mkdir(parents=True, exist_ok=True)

   with open(nome_arquivo, 'wb') as f_out:
      writer.write(f_out)
'''

arquivos = Path.cwd() / 'saida' / 'relatorios_individuais.pdf'

merger = PdfWriter()

# Ordem Aleatória de merge dos arquivos PDF
# for arquivo in arquivos.iterdir():
#    merger.append(arquivo)

for arquivo in sorted(arquivos.iterdir(), key=lambda x: (str(x))):
   merger.append(arquivo)

with open(Path('mergeado.pdf'), 'wb') as saida:
   merger.write(saida)

merger.close()
