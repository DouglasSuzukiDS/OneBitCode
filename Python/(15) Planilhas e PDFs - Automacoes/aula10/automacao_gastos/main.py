# Aula10 - Resolucao: Totalizador de Gastos

from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font
from fpdf import FPDF

class ReceiptPDF(FPDF):
   def header(self):
      self.set_font("Helvetica", "B", 14)
      self.set_text_color(31, 78, 120)
      self.cell(w=0, h=8, text="DEV ENTERPRISE", new_x="LMARGIN", new_y="NEXT")

      self.set_font("Helvetica", "", 9)
      self.set_text_color(110, 110, 110)
      self.cell(w=0, h=4, text="Serviços de Automação e Soluções Digitais", new_x="LMARGIN", new_y="NEXT")

      # Separador superior
      self.set_draw_color(220, 225, 230)
      self.set_line_width(0.5)
      self.ln(3)
      self.line(10, self.get_y(), 200, self.get_y())
      self.ln(6)

   def footer(self):
      self.set_y(-15)
      self.set_font("Helvetica", "I", 8)
      self.set_text_color(150, 150, 150)
      self.cell(w=0, h=10, text=f"Página {self.page_no()} de {{nb}}", align="C")

def xlsx_file_data(file: Path) -> list[tuple]:
   wb = load_workbook(file)

   if not wb:
      exit()

   ws = wb.active

   data = []
   for line in ws.iter_rows(min_row=2, max_row=ws.max_row, values_only=True):
      data.append(line)

   formated_data = format_file_data(data)

   return formated_data

def format_file_data(data: list) -> list:
   lines = []
   
   for line in data:
      lines.append({
         'month': line[0],
         'value': line[1]
      })

   return lines

'''1. Abrir o arquivo gastos.xlsx.
      Percorrer as linhas a partir da linha 2 e somar todos os valores da coluna B.
      Escrever na linha seguinte ao último registro:
      Coluna A: "Total"
      Coluna B: o valor total somado.
      Salvar as alterações na própria planilha.'''
def sum_total():
   path_spreadsheet = Path('gastos.xlsx')

   wb = load_workbook(path_spreadsheet, data_only=True)
   ws = wb.active

   if not wb:
      exit()         

   total = 0
   for line in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=2, values_only=True):
      total += float(line[0])

   last_line = ws.max_row + 1
   ws[f'A{last_line}'] = 'Total'
   ws[f'B{last_line}'] = f'{total:.2f}'

   wb.save(path_spreadsheet)

'''2. Gerar o Comprovante (fpdf2):
      Criar um arquivo PDF (comprovante.pdf).
      Adicionar:
         Um título: "Fechamento de Despesas".
      Uma frase informativa com o resultado:
         "O total de despesas apurado foi de: R$ <valor_somado>."
      Salvar o arquivo no mesmo diretório.'''

def generate_receipt():
   data = xlsx_file_data('gastos.xlsx')
   total = float(str(data[-1]['value']).replace(',', '.'))

   receipt = ReceiptPDF(orientation="portrait", unit="mm", format="A4")
   receipt.set_auto_page_break(auto=True, margin=20)
   receipt.add_page()

   # --- 1. Identificação do Recibo e Metadados ---
   receipt.set_font("Helvetica", "B", 16)
   receipt.set_text_color(40, 40, 40)
   receipt.cell(w=0, h=10, text="Fechamento de Despesas", align="L", new_x="LMARGIN", new_y="NEXT")

   # --- 2. Tabela Dinâmica com pdf.table() ---
   with receipt.table() as table:
      # Table head
      receipt.set_font("Helvetica", "B", 9)
      th = ['Mes de referencia', 'Valor gasto']
      header = table.row()

      for title in th:
         header.cell(title)

      # Table data
      receipt.set_font("Helvetica", "", 9)

      for index, line in enumerate(data):
         row = table.row()
         is_last = index == len(data) - 1
         value = float(str(line['value']).replace(',', '.'))
         formatted_value = f"R$ {value:,.2f}"

         if is_last:
            receipt.set_font("Helvetica", "B", 11)
            receipt.set_fill_color(235, 243, 255)
            receipt.set_draw_color(31, 78, 120)

            row.cell('Valor total dos gastos:')
            row.cell(formatted_value)
         else:
            row.cell(line['month'])
            row.cell(formatted_value)

   # --- 3. Frase descritiva com o valor total gasto ---
   receipt.ln(12)
   receipt.set_font("Helvetica", "I", 9)
   receipt.set_text_color(80, 80, 80)

   text = f'O total de despesas apurado foi de: R$ {total:,.2f}.'
   receipt.cell(text=text)

   receipt.ln(2)

   # # --- 4. Exportação ---
   output = Path.cwd() / 'comprovante.pdf'
   receipt.output(output)
   print(f"Recibo gerado")

if __name__ == '__main__':
   # sum_total()
   generate_receipt()