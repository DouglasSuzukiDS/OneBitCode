# Aula09 - Extração de Texto com OCR
import platform
import shutil
from pathlib import Path
import pytesseract
from PIL import Image
import cv2

def configurar_pytesseract():
   """Configura o caminho do executável do Tesseract de forma agnóstica ao SO."""
   sistema = platform.system()

   if sistema == "Windows":
      caminhos_padrao = [
         Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe"),
         Path(r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"),
         Path.home() / r"AppData\Local\Programs\Tesseract-OCR\tesseract.exe",
      ]

      for caminho in caminhos_padrao:
         if caminho.exists():
            pytesseract.pytesseract.tesseract_cmd = str(caminho)
            return

   # No Linux e macOS, verifica se o binário está no PATH global
   if not shutil.which("tesseract") and sistema != "Windows":
      raise RuntimeError(
         "Tesseract não encontrado no PATH. Instale via apt/brew."
      )

configurar_pytesseract()

def pre_processar_imagem(caminho_imagem: str):
   # 1. Carrega em tons de cinza
   imagem = cv2.imread(caminho_imagem, cv2.IMREAD_GRAYSCALE)

   # 2. Redimensiona (aumenta o DPI se o texto for muito pequeno)
   imagem = cv2.resize(imagem, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

   # 3. Binarização: transforma em preto e branco absoluto (remove fundos cinzas e sombras)
   _, imagem_binarizada = cv2.threshold(imagem, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)


   cv2.imwrite("imagem.jpg", imagem_binarizada)  # Salva a imagem binarizada para inspeção

   return imagem_binarizada

# # Testando imagem tratada
# imagem_tratada = pre_processar_imagem("nota_com_ruido.png")
# texto = pytesseract.image_to_string(imagem_tratada, lang="por")
# print(texto)

imagem = pre_processar_imagem("documentos/comprovante.jpg")

config = r'--psm 6 -c tessedit_char_whitelist=0123456789.,R$'
# imagem = Image.open("documentos/comprovante.jpg")

texto_extraido:str = pytesseract.image_to_string(imagem, lang="por", config=config)

print(texto_extraido.strip())

dados = pytesseract.image_to_data(imagem, lang="por", output_type=pytesseract.Output.DICT)
# Dados retorna um dicionario com: left, top, width, height, text. cont (0 a 100)

for i in range(len(dados['text'])):
   if int(dados['conf'][i]) > 60:  # Filtra por confiança maior que 60%
      palavra = dados['text'][i].strip()
      confianca = dados['conf'][i]

      if not palavra or confianca < 60:
         continue

      x, y, w, h = dados["left"][i], dados["top"][i], dados["width"][i], dados["height"][i]
      # print(f"Palavra: '{palavra:<15}' | Confiança: {confianca}% | Caixa: ({x}, {y}, {w}, {h})")

