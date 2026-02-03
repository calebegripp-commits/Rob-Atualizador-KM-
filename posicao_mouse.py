import pyautogui
import time

print("Posicione o mouse sobre o botão em até 5 segundos...")
time.sleep(7)  # tempo para você colocar o mouse no lugar
pos = pyautogui.position()
print("Coordenadas do botão:", pos)