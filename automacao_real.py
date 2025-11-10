import pyautogui
import time 
import pandas as pd

pyautogui.PAUSE = 0.5
df = pd.read_excel("c:\Users\kauen\Downloads\Controle Apropriação UTI Movel.xlsx")

time.sleep(5) # Tempo para o usuário se preparar

# Abrir o menu iniciar
pyautogui.moveTo(x=683, y=1056, duration= 1) # Move o mouse para o botao do menu iniciar
pyautogui.click(x=683, y=1056) # Clica no botao do menu iniciar
pyautogui.write("conexao de area de trabalho remoto") # Escreve no menu iniciar
pyautogui.press("Enter") # Pressiona a tecla Enter

# Aguardar o aplicativo abrir
pyautogui.moveTo(x=1079, y=461) # Move o mouse para o campo de entrada do computador 
pyautogui.click(x=1079, y=461) # Clica no campo de entrada do computador
time.sleep(1) # Aguarda um momento

# Digitar entrar do computador remoto
pyautogui.moveTo(x=1059, y=569) # Move o mouse para o campo de entrada do computador remoto
pyautogui.click(x=1059, y=569) # Clica no campo de entrada do computador remoto
time.sleep(5) # Aguarda o campo estar pronto
pyautogui.moveTo(x=58, y=94) # Move o mouse para o botao de dominio
pyautogui.click(x=58, y=94) # Clica no botao de dominio
pyautogui.moveTo(x=99, y=360) # Move o mouse para o botao de contabilidade
pyautogui.click(x=99, y=360) # Clica no botao de contabilidade
pyautogui.moveTo(x=363, y=76) # Move o mouse para o botao de movimentos
pyautogui.click(x=363, y=76) # Clica no botao de movimentos
time.sleep(1) # Aguarda um momento
pyautogui.moveTo(x=432, y=130) # Move o mouse para o botao de consuta e movimentos
pyautogui.click(x=432, y=130) # Clica no botao de consulta e movimentos
