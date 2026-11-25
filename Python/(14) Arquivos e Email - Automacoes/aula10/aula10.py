# Aula10 - Empacotando seus scripts
from pathlib import Path
import sys
import shutil

def obter_caminho(nome_arquivo: str) -> Path:
   """
      Retorna o caminho correto de um arquivo ou imagem embutido,
      funcionando tanto ao rodar o script quanto dentro do .exe.
   """
   if hasattr(sys, "_MEIPASS"):
      # Rodando como executável empacotado: busca na pasta temporária
      base = Path(sys._MEIPASS)
   else:
      # Rodando como script normal no VS Code: busca na pasta do projeto
      base = Path(__file__).resolve().parent

   return base / nome_arquivo

# arquivo = Path('documentos/exemplo.pdf')
arquivo = obter_caminho('documentos/exemplo.txt')
pasta_destino = Path.cwd() / 'relatorios'
pasta_destino.mkdir(exist_ok=True)
shutil.copy(arquivo, pasta_destino / 'relatorio.txt')

print(f'Arquivo existe: {arquivo.exists()}')
print('A automacao foi executada')

# pyinstaller --onefile aula10.py => Gera os arquivos executáveis
# ./dist/aula10 => Executa o arquivo aula10 pode gerar bloqueios do windows por nao estar assinado digitalmente
# ./dist/aula10/aula10 => Executa o arquivo aula10 sem os bloqueios do windows
# pyinstaller --onefile --add-data 'documentos;documentos' aula10.py