# Aula01 - Automatizando o mouse com PyAutoGUI
import pyautogui
import time

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5

largura, altura = pyautogui.size()
print(f"Resolucao atual: {largura}x{altura} pixels")

# time.sleep(5)

posicao_atual = pyautogui.position()
print(f"Posicao atual do cursor: X={posicao_atual.x}, Y={posicao_atual.y}")

# py -m pyautogui => Para pegar posicao e RGB de onde o mouse esta
   # pip install --upgrade pillow pyscreeze => Necessario atualziar as libs                                                     

# pyautogui.moveTo(500, 500, duration=1)

# pyautogui.move(xOffset=-30, yOffset=100)

# Lembrar que a posicao de X e Y e relativoa sua screen
# pyautogui.moveTo(x=2119, y=106, duration=1)
# pyautogui.click()

# pyautogui.click(x=2119, y=106, duration=1) # Aqui ja move a clica
# pyautogui.doubleClick(x=2119, y=106, duration=1) # => Clique duplo
# pyautogui.rightClick(x=2119, y=106, duration=1) # => Clique direito
# pyautogui.tripleClick(x=2119, y=106, duration=1) # => Clique triplo

# Clica na pasta, pega o arquivo e solta na raiz
# pyautogui.click(2070, 125, duration=1)
# pyautogui.mouseDown(2070, 145, duration=1)
# pyautogui.moveTo(2070, 200, duration=1)
# pyautogui.mouseUp(button='left')

# pyautogui.click(2070, 125, duration=1)
# pyautogui.moveTo(2070, 145, duration=1)
# pyautogui.dragTo(2070, 200, duration=1) # => Arrasta o mouse para a posicao

# pyautogui.scroll(-500)

# Abre o programa nessa posicao 
pyautogui.click(2353, 743, duration=1)