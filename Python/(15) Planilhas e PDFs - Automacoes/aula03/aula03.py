# Aula03 - Operações em planilhas
from openpyxl import Workbook, load_workbook
from pathlib import Path
import formulas
from openpyxl.chart import BarChart, Reference

# Criacao da planilha
'''wb = Workbook()
ws = wb.active

if not ws:
   exit()

ws.title = 'Consolidado'

# Inserindo dados base
ws['A1'] = 'Mes'
ws['B1'] = 'Faturamento'

ws.append(['Janeiro', 15000])
ws.append(['Fevereiro', 18500])
ws.append(['Marco', 22000])
ws.append(['Abril', 17500])

ws['A6'] = 'Total:'
ws['B6'] = '=SUM(B2:B5)'

ultima_linha = ws.max_column
ws[f'B{ultima_linha + 1}'] = f'=SUM(B2:B{ultima_linha})'

wb.save(Path('relatorios/temp.xlsx'))'''

'''xl_model = formulas.ExcelModel().loads('relatorios/temp.xlsx').finish()
xl_model.calculate()
xl_model.write(dirpath='.')'''

wb = load_workbook(Path('relatorios/temp2.xlsx'), data_only=True)

ws = wb.active

if not ws:
   exit()

'''for linha in ws.iter_rows(min_row=1, max_row=ws.max_row, values_only=True):
   print(linha)'''

grafico = BarChart()
grafico.title = 'Faturamento por Mes'
grafico.style = 10
grafico.y_axis.title = 'Valor em R$'
grafico.x_axis.title = 'Periodo'
grafico.type = 'col'

dados = Reference(ws, min_col=2, min_row=1, max_row=5)

categorias = Reference(ws, min_col=1, min_row=2, max_row=5)

grafico.add_data(dados, titles_from_data=True)
grafico.set_categories(categorias)

ws.add_chart(grafico, 'D2')

wb.save(Path('relatorios/TEMP2.xlsx'))