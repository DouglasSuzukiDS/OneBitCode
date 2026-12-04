# Aula02 - Automatizando o teclado
import pyautogui
import time
import pyperclip

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5

# time.sleep(2)
# pyautogui.write('Hello World!', interval=0.1) # => Escreve o texto com intervalo de 0.1s entre cada letra

texto_corporativo = 'Relatório de Operações: Fechamento Contábil — Seção Sul & Ações Concluídas.'

# pyperclip.copy(texto_corporativo)
# time.sleep(1)
# pyautogui.hotkey('ctrl', 'v') 

# time.sleep(1)
# pyautogui.press('down', presses=3, interval=0.5)

# pyautogui.press(['down', 'down', 'space'])

# Exemplo para selecionar um caractere
# pyautogui.keyDown('shift')
# pyautogui.press('left')
# pyautogui.keyUp('shift')
# 'abcd'

# Exemplo para clicar no navegador pesquisar
pyautogui.click(115, 1057, duration=1)
pyautogui.click(929, 568, duration=1)
time.sleep(1)
pyautogui.write('O que faz a lib PyAutoGui?', interval=0.1)
pyautogui.press('enter')