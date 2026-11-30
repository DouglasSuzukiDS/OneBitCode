# Aula05 - Criando PDF's
from pathlib import Path
from fpdf import FPDF

pdf = FPDF(orientation='portrait', unit='mm', format='A4')

pdf.add_page()

pdf.set_font(family='Helvetica', style='B', size=16)

pdf.cell(
   w=0, 
   h=12, 
   txt='COMUNICADO OFICIAL',
   align='C',
   new_x='LMARGIN',
   new_y='NEXT'
)

# pdf.cell(
#    w=0, 
#    h=12, 
#    txt='COMUNICADO OFICIAL',
#    align='C',
#    new_x='LMARGIN',
#    new_y='NEXT'
# )

pdf.ln(5)

pdf.set_font(family='Helvetica', style='', size=11)

pdf.set_text_color(31, 78, 120)
pdf.set_fill_color(240, 240, 240)
pdf.set_draw_color(180, 180, 180)

texto_longo = (
   "Informamos que a partir da próxima segunda-feira todas as solicitações "
   "de faturamento e notas fiscais passarão a ser validadas diretamente "
   "pelo sistema automatizado em Python. Certifique-se de preencher todas "
   "as informações no formulário padrão com atenção aos prazos estabelecidos."
)

pdf.multi_cell(
   w=0, 
   h=6, 
   txt=texto_longo, 
   align='J',
   fill=True,
   border=1,
   new_x='LMARGIN',
   new_y='NEXT'
)

pdf.set_line_width(0.5)
# Configura a cor da linha
pdf.set_fill_color(70, 70, 70)

posicao_y = pdf.get_y() + 4

pdf.line(10, posicao_y, 200, posicao_y)

pdf.set_y(posicao_y + 6)

caminho_saido = Path.cwd() / 'pdfs' / 'documento_inicial.pdf'
caminho_saido.parent.mkdir(parents=True, exist_ok=True)

pdf.output(caminho_saido)