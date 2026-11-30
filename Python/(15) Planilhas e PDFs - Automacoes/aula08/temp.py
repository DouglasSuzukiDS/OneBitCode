from pathlib import Path
from fpdf import FPDF

class ReciboPDF(FPDF):
   def header(self):
      self.set_font("Helvetica", "B", 14)
      self.set_text_color(31, 78, 120)
      self.cell(w=0, h=8, text="ONEBITCODE ENTERPRISE", new_x="LMARGIN", new_y="NEXT")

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

def gerar_recibo_prestacao(dados_cliente: dict, itens: list[dict], arquivo_saida: Path):
   pdf = ReciboPDF(orientation="portrait", unit="mm", format="A4")
   pdf.set_auto_page_break(auto=True, margin=20)
   pdf.add_page()

   # --- 1. Identificação do Recibo e Metadados ---
   pdf.set_font("Helvetica", "B", 16)
   pdf.set_text_color(40, 40, 40)
   pdf.cell(w=0, h=10, text="RECIBO DE PRESTAÇÃO DE SERVIÇOS", align="L", new_x="LMARGIN", new_y="NEXT")

   pdf.ln(2)

   # Painel com dados do cliente
   pdf.set_fill_color(248, 250, 252)
   pdf.set_draw_color(226, 232, 240)
   pdf.rect(10, pdf.get_y(), 190, 22, style="DF")

   pos_y_bloco = pdf.get_y() + 3
   pdf.set_xy(14, pos_y_bloco)
   pdf.set_font("Helvetica", "B", 9)
   pdf.cell(w=25, h=5, text="Cliente:")
   pdf.set_font("Helvetica", "", 9)
   pdf.cell(w=80, h=5, text=dados_cliente["nome"])

   pdf.set_font("Helvetica", "B", 9)
   pdf.cell(w=25, h=5, text="Recibo N°:")
   pdf.set_font("Helvetica", "", 9)
   pdf.cell(w=0, h=5, text=dados_cliente["numero_recibo"], new_x="LMARGIN", new_y="NEXT")

   pdf.set_x(14)
   pdf.set_font("Helvetica", "B", 9)
   pdf.cell(w=25, h=5, text="Documento:")
   pdf.set_font("Helvetica", "", 9)
   pdf.cell(w=80, h=5, text=dados_cliente["cpf_cnpj"])

   pdf.set_font("Helvetica", "B", 9)
   pdf.cell(w=25, h=5, text="Emissão:")
   pdf.set_font("Helvetica", "", 9)
   pdf.cell(w=0, h=5, text=dados_cliente["data"], new_x="LMARGIN", new_y="NEXT")

   pdf.set_y(pos_y_bloco + 24)

   # --- 2. Tabela Dinâmica com pdf.table() ---
   total_geral = sum(item["quantidade"] * item["unitario"] for item in itens)

   with pdf.table(
      col_widths=(65, 15, 25, 25),
      text_align=("LEFT", "CENTER", "RIGHT", "RIGHT"),
      line_height=7
   ) as tabela:
      # Cabeçalho da grade
      pdf.set_font("Helvetica", "B", 9)
      cabecalho = tabela.row()
      for tit in ["Descrição do Serviço", "Qtd", "Valor Unit.", "Subtotal"]:
         cabecalho.cell(tit)

      # Dados da grade
      pdf.set_font("Helvetica", "", 9)
      for item in itens:
         subtotal = item["quantidade"] * item["unitario"]
         linha = tabela.row()
         linha.cell(item["descricao"])
         linha.cell(str(item["quantidade"]))
         linha.cell(f"R$ {item['unitario']:,.2f}")
         linha.cell(f"R$ {subtotal:,.2f}")

   # --- 3. Bloco de Fechamento Financeiro ---
   pdf.ln(4)
   pdf.set_x(120)
   pdf.set_font("Helvetica", "", 10)
   pdf.cell(w=40, h=6, text="Subtotal Itens:", align="R")
   pdf.cell(w=30, h=6, text=f"R$ {total_geral:,.2f}", align="R", new_x="LMARGIN", new_y="NEXT")

   pdf.set_x(120)
   pdf.set_font("Helvetica", "B", 11)
   pdf.set_fill_color(235, 243, 255)
   pdf.set_draw_color(31, 78, 120)
   pdf.cell(w=40, h=9, text="Valor Total:", border="TB", fill=True, align="R")
   pdf.cell(w=30, h=9, text=f"R$ {total_geral:,.2f}", border="TB", fill=True, align="R", new_x="LMARGIN", new_y="NEXT")

   # --- 4. Declaração de Quitação ---
   pdf.ln(12)
   pdf.set_font("Helvetica", "I", 9)
   pdf.set_text_color(80, 80, 80)
   declaracao = (
      "Declaramos que recebemos os valores discriminados acima referentes aos serviços prestados, "
      "conferindo plena e geral quitação pela obrigação financeira descrita neste recibo."
   )
   pdf.multi_cell(w=0, h=5, text=declaracao, align="C")

   # --- 5. Exportação ---
   arquivo_saida.parent.mkdir(parents=True, exist_ok=True)
   pdf.output(arquivo_saida)
   print(f"Recibo gerado com sucesso em: {arquivo_saida.name}")

if __name__ == "__main__":
   cliente_teste = {
      "nome": "Acme Inovações Ltda",
      "cpf_cnpj": "12.345.678/0001-90",
      "numero_recibo": "2026-REC-0142",
      "data": "15/09/2026"
   }

   itens_teste = [
      {"descricao": "Pipeline de Automação Python com Selenium", "quantidade": 1, "unitario": 3500.00},
      {"descricao": "Consolidador Automático de Planilhas Excel", "quantidade": 2, "unitario": 850.00},
      {"descricao": "Módulo Extrator de Dados Fiscais de PDFs", "quantidade": 1, "unitario": 1200.00},
   ]

   saida = Path.cwd() / "saida" / "recibo_prestacao_servicos.pdf"
   gerar_recibo_prestacao(cliente_teste, itens_teste, saida)