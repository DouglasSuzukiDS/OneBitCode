from pathlib import Path
from fpdf import FPDF

def gerar_comunicado_pdf(caminho_arquivo: Path):
   pdf = FPDF(orientation="portrait", unit="mm", format="A4")
   pdf.set_auto_page_break(auto=True, margin=15)
   pdf.add_page()

   # --- 1. Cabeçalho Principal ---
   pdf.set_font("Helvetica", style="B", size=18)
   pdf.set_text_color(43, 87, 154)  # Azul
   pdf.cell(w=0, h=12, text="EMPRESA DE TECNOLOGIA S.A.", align="C", new_x="LMARGIN", new_y="NEXT")

   pdf.set_font("Helvetica", style="", size=10)
   pdf.set_text_color(100, 100, 100)  # Cinza
   pdf.cell(w=0, h=6, text="Departamento de Operações e Automação", align="C", new_x="LMARGIN", new_y="NEXT")

   # Linha divisória
   y_atual = pdf.get_y() + 2
   pdf.set_draw_color(43, 87, 154)
   pdf.set_line_width(0.8)
   pdf.line(10, y_atual, 200, y_atual)
   pdf.set_y(y_atual + 8)

   # --- 2. Metadados do Documento (Tabela Simples) ---
   pdf.set_font("Helvetica", style="B", size=10)
   pdf.set_text_color(0, 0, 0)

   # Rótulo e valor lado a lado (células adjacentes)
   pdf.cell(w=35, h=7, text="Data de Emissão:")
   pdf.set_font("Helvetica", style="", size=10)
   pdf.cell(w=0, h=7, text="14/09/2026", new_x="LMARGIN", new_y="NEXT")

   pdf.set_font("Helvetica", style="B", size=10)
   pdf.cell(w=35, h=7, text="Responsável:")
   pdf.set_font("Helvetica", style="", size=10)
   pdf.cell(w=0, h=7, text="Equipe de Engenharia de Dados", new_x="LMARGIN", new_y="NEXT")

   pdf.ln(4)

   # --- 3. Caixa de Destaque ---
   pdf.set_fill_color(242, 245, 250)
   pdf.set_draw_color(200, 210, 230)
   pdf.set_font("Helvetica", style="B", size=11)
   pdf.set_text_color(30, 60, 110)

   pdf.cell(
      w=0,
      h=10,
      text="  ASSUNTO: Transição para Rotinas Automatizadas",
      border=1,
      fill=True,
      new_x="LMARGIN",
      new_y="NEXT"
   )

   pdf.ln(5)

   # --- 4. Corpo do Texto ---
   pdf.set_font("Helvetica", style="", size=10)
   pdf.set_text_color(30, 30, 30)

   corpo = (
      "Este documento oficializa a conclusão da primeira fase de implementação dos scripts "
      "de automação de relatórios. A partir desta data, a extração de dados fiscais e o envio "
      "de resumos operacionais por e-mail passam a rodar de maneira programada, eliminando a "
      "necessidade de fechamentos manuais de planilhas ao final de cada dia útil."
   )
   pdf.multi_cell(w=0, h=6, text=corpo, align="J")

   # --- 5. Gravação do Arquivo ---
   caminho_arquivo.parent.mkdir(parents=True, exist_ok=True)
   pdf.output(caminho_arquivo)
   print(f"PDF gerado com sucesso em: {caminho_arquivo.name}")

if __name__ == "__main__":
   destino = Path.cwd() / "saida" / "comunicado_oficial.pdf"
   gerar_comunicado_pdf(destino)