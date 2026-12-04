from pathlib import Path
import time
import pyautogui
import time

# pyautogui.screenshot(Path('print.png'))
# imagem_memoria = pyautogui.screenshot()
# print(imagem_memoria.size)

# pyautogui.screenshot(Path('print.png'), region=(0, 0, 200, 200)) #(x, y, w, h)

pyautogui.useImageNotFoundException(False)  # desabilita a exceção de imagem não encontrada

coordernadas = pyautogui.locateCenterOnScreen('image.png', confidence=0.8, grayscale=True)  # confidence é a precisão da busca

if coordernadas is None:
   print('Imagem nao encontrado na tela')
   exit()

print(f'Botao entrado em: X={coordernadas.x}, Y={coordernadas.y}')
pyautogui.click(coordernadas)  

def aguardar_e_clicar(
   caminho_imagem: str,
   timeout: int = 15,
   confidence: float = 0.8,
   intervalo: float = 0.5
) -> bool:
   """Tenta localizar um elemento visual até que ele apareça ou o tempo limite expire."""
   inicio = time.time()
   pyautogui.useImageNotFoundException(False)

   while time.time() - inicio < timeout:
      ponto = pyautogui.locateCenterOnScreen(caminho_imagem, confidence=confidence)
      if ponto is not None:
         pyautogui.click(ponto)
         return True
      time.sleep(intervalo)

   return False