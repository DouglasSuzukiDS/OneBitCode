from pathlib import Path
from openpyxl import load_workbook
from fpdf import FPDF

DIRETORIO_RAIZ = Path(__file__).resolve().parent
CAMINHO_PLANILHA = DIRETORIO_RAIZ / "gastos.xlsx"
CAMINHO_PDF = DIRETORIO_RAIZ / "comprovante.pdf"

def processar_gastos():
   wb = load_workbook(CAMINHO_PLANILHA)
   ws = wb.active

   total_gastos = 0.0

   if not ws:
      print('Erro ao abrir a ata (tab) da planilha')
      exit()

   for linha in ws.iter_rows(min_row=2, max_row=ws.max_row, values_only=True):
      _, valor = linha

      total_gastos += float(valor)

   linha_fechamento = ws.max_row + 1
   ws.cell(row=linha_fechamento, column=1, value="Total")
   ws.cell(row=linha_fechamento, column=2, value=total_gastos)

   wb.save(CAMINHO_PLANILHA)
   print(f"✓ Planilha atualizada. Total calculado: R$ {total_gastos:.2f}")

   pdf = FPDF(orientation="P", unit="mm", format="A4")
   pdf.add_page()

   # Título do documento
   pdf.set_font("Helvetica", style="B", size=16)
   pdf.cell(
      w=0,
      h=12,
      text="Fechamento de Despesas",
      align="C",
      new_x="LMARGIN",
      new_y="NEXT",
   )
   pdf.ln(8)

   # Mensagem informativa com o valor apurado
   pdf.set_font("Helvetica", size=12)
   texto_resumo = f"O total de despesas apurado foi de: R$ {total_gastos:.2f}."
   pdf.cell(
      w=0,
      h=10,
      text=texto_resumo,
      align="L",
      new_x="LMARGIN",
      new_y="NEXT",
   )

   # Gravação do PDF no disco
   pdf.output(CAMINHO_PDF)
   print(f"Comprovante gerado com sucesso em: {CAMINHO_PDF.name}")

if __name__ == "__main__":
   processar_gastos()