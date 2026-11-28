# Aula02 - Lendo planilhas
from pathlib import Path
from openpyxl import load_workbook

caminho_planilha = Path('relatorios/relatorios_vendas.xlsx')

wb = load_workbook(caminho_planilha, data_only=True) # Valor calculado

print(wb.sheetnames)

ws = wb.active

if not ws:
   exit()  

print(f'Total linhas: {ws.max_row}')
print(f'Total colunas: {ws.max_column}')

vendedor_destaque = ws['B2'].value
valor_venda = ws.cell(row=2, column=4).value

print(vendedor_destaque, f'Vendas: R${valor_venda:.2f}')

for linha in ws.iter_rows(min_row=2, max_row=ws.max_row, values_only=True):
   codigo, vendedor, regiao, valor = linha

   print(f'[{codigo}] {vendedor} - {regiao} - R$ {valor:.2f}')

gerador_linhas = ws.iter_rows(values_only=True)

cabecalhos = next(gerador_linhas)

registros = []

for linha in gerador_linhas:
   if not any(celula is not None for celula in linha):
      continue

   item_dicionario = dict(zip(cabecalhos, linha))
   registros.append(item_dicionario)

for registro in registros:
   print(f'Vendedor: {registro["Vendedor"]} | Total: R$ {registro["Total Venda"]:.2f}')