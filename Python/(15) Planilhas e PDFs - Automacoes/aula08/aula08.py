# Aula08 - Relatórios e recibos em PDF
from fpdf import FPDF

class DocumentoCorporativo(FPDF):
   def header(self):
      # Cabeçalho do documento
      self.set_font('Helvetica', 'B', 12)
      self.set_text_color(31, 78, 120)
      self.cell(
         w=0, h=8, text='ONEBITCODE TECH CONSULTING', new_x='LMARGIN', new_y='NEXT'
      )

      # Linha horizontal de divisao
      self.set_draw_color(210, 215, 220)
      self.set_line_width(0.4)
      posicao_y = self.get_y() + 2
      self.line(10, posicao_y, 200, posicao_y)

      self.set_y(posicao_y + 8)

   def footer(self):
      # Rodapé do documento
      self.set_y(-15)
      self.set_font('Helvetica', 'I', 9)
      self.set_text_color(130, 130, 130)
      self.cell(
         w=0, h=10, txt=f'Página {self.page_no()} de {{nb}}', align='C'
      )

pdf = DocumentoCorporativo(orientation='portrait', unit='mm', format='A4')

pdf.add_page()

cabecalho_servicos = ['Descrição do Item', 'Qtd', 'Unitário', 'Subtotal']
dados_servicos = [
   ['Desenvolvimento de Bot RPA', '1', 'R$ 4.500,00', 'R$ 4.500,00'],
   ['Configuração de Banco de Dados', '2', 'R$ 1.200,00', 'R$ 2.400,00'],
   ['Auditoria de Pipeline de Dados', '1', 'R$ 1.800,00', 'R$ 1.800,00'],
]

with pdf.table(
   col_widths=[60, 15, 25, 25],
   text_align=['LEFT', 'CENTER', 'RIGHT', 'RIGHT'],
   line_height=8
) as table:
   cabecalho = table.row()

   for servico in cabecalho_servicos:
      cabecalho.cell(servico)

   for linha in dados_servicos:
      nova_linha = table.row()

      for valor in linha:
         nova_linha.cell(valor)

pdf.add_page()
pdf.output('relatorio_corporativo.pdf')