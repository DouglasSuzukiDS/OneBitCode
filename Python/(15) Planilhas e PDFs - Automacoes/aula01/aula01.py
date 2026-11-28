# Aula01 - Criando planilhas com openpyxl
from pathlib import Path
from openpyxl import Workbook
from openpyxl.worksheet.worksheet import Worksheet
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

wb = Workbook()

ws = wb.active

if not ws:
   exit()

ws.title = 'Vendas'

caminho_saida = Path.cwd() / 'relatorios' / 'vendas_iniciais.xlsx'
caminho_saida.parent.mkdir(parents=True, exist_ok=True)

ws_devolucoes: Worksheet = wb.create_sheet(title='Devolucoes')
ws_config: Worksheet = wb.create_sheet(title='Parametros', index=0)

ws_devolucoes.sheet_properties.tabColor = "1DC2DF"

ws_config['A1'] = 'Valor definido'
ws_config.cell(row=2, column=1, value='1234')

cabecalho = ['ID Pedido', 'Cliente', 'Produto', 'Valor (R$)']
ws_devolucoes.append(cabecalho)

pedidos = [
   [1001, 'Tech Corp', 'Monitor Ultrawide', 1850.00],
   [1002, 'Alpha Code', 'Teclado Mecanico', 350.00],
   [1003, 'Dev Solutions', 'Cadeira Ergonomica', 1200.00],
]

for item in pedidos:
   ws_devolucoes.append(item)

linha_cabecalho = 1
estilo_fonte = Font(name='Arial', size=11, bold=True, color='FFFFFF')
estilo_fundo = PatternFill(start_color='1F4E78', end_color='1F4E78', fill_type='solid')
alinhamento_centralizado = Alignment(horizontal='center', vertical='center')

for coluna in range(1, 5):
   celula = ws_devolucoes.cell(row=linha_cabecalho, column=coluna)
   celula.font = estilo_fonte
   celula.fill = estilo_fundo
   celula.alignment = alinhamento_centralizado

for coluna in ws_devolucoes.columns:
   comprimento_maximo = 0
   letra_coluna = get_column_letter(coluna[0].column)

   for celula in coluna:
      if not celula.value:
         continue
           
      comprimento_maximo = max(comprimento_maximo, len(str(celula)))

   ws_devolucoes.column_dimensions[letra_coluna].width = max(comprimento_maximo + 3, 12)

wb.save(caminho_saida) 