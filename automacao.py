import pyautogui
import time


pyautogui.PAUSE = 0.5   # é para mover o mouse no tempo adequado
#pegar posiçao do mouse e da tela
time.sleep(5)
print(pyautogui.position())

# funçao do mouse
time.sleep(5) # é o tempo de execuçao da automaçao
# pyautogui.click(x=2933, y=81) # clica na posiçao
# pyautogui.doubleClick(x=2933, y=81) # da um duplo clique na posiçao
# pyautogui.rightClick(x=2933, y=81) # clica    com o botao direito do mouse na posiçao         
# pyautogui.moveTo(x=2933, y=81, duration=1) # move o mouse para a posiçao em 1 segundo
pyautogui.moveTo(x=2820, y=928, duration=1) # move o mouse para a posiçao instantaneamente   
pyautogui.click(x=2841, y=924) # serve pra clicar no botao
# pyautogui.scroll() # serve para escrolar a tela (Se for negativo a fagina desse se for fositivo a tela sobe)

# Função do teclado
pyautogui.write("conexao de area de trabalho remoto") # serve pra escrever na tela
pyautogui.hotkey("fn", "fn2") # serve pra fazer atalhos
pyautogui.press("enter") # serve pra clicar em alguma tecla