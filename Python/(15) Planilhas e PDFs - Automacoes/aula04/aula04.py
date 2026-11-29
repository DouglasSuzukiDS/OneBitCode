# Aula04 - Concatenando planilhas
from pathlib import Path
from openpyxl import load_workbook, Workbook

pasta_origem = Path("relatorios")

# Busca todas as planilhas da pasta
planilhas = []
for arquivo in pasta_origem.glob("*.xlsx"):
   # Ignora arquivos de trava temporária do Excel
   if "~$" in arquivo.name or "~lock" in arquivo.name:
      continue
   planilhas.append(arquivo)

print(f"Planilhas válidas para processamento: {len(planilhas)}")

wb_destino = Workbook()
ws_destino = wb_destino.active

if not ws_destino:
  exit()

ws_destino.title = "Consolidado"

primeiro_arquivo = True

for caminho in planilhas:
   wb_origem = load_workbook(caminho, data_only=True)
   ws_origem = wb_origem.active

   if not ws_origem:
      continue

   # Se for o primeiro arquivo, lê a partir da linha 1 (incluindo cabeçalho)
   # Nos arquivos seguintes, começa da linha 2
   linha_inicial = 1 if primeiro_arquivo else 2

   for linha in ws_origem.iter_rows(min_row=linha_inicial, values_only=True):
      # Ignora linhas totalmente vazias que possam existir no final da planilha
      if any(celula is not None for celula in linha):
         ws_destino.append(list(linha))

   primeiro_arquivo = False

wb_destino.save(Path("relatorios/planilhas_concatenadas.xlsx"))