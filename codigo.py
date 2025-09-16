import pyautogui
import time

pyautogui.PAUSE = 1
# Passo 1: Entrar no sistema da empresa - https://dlp.hashtagtreinamentos.com/python/intensivao/login
pyautogui.press('win')
pyautogui.write('chrome')
pyautogui.press('enter')

# Digitar o site
time.sleep(2)
pyautogui.write('https://dlp.hashtagtreinamentos.com/python/intensivao/login')
pyautogui.press('enter')

# Esperar a página carregar
time.sleep(3)
# Passo 2: Fazer o login
pyautogui.click(x=662, y=465)
pyautogui.write('jp@gmail.com')

pyautogui.press('tab')
pyautogui.write('123456')

pyautogui.press('tab')
pyautogui.press('enter')

time.sleep(3)


# Passo 3: Importar a base de dados
import pandas

tabela = pandas.read_csv("produtos.csv")

print(tabela)

# Passo 4: Cadastrar 1 produto
pyautogui.click(x=709, y=316)
codigo = "MOLO000251"
pyautogui.write(codigo)

pyautogui.press('tab')
marca = "Logitech"
pyautogui.write(marca)

pyautogui.press('tab')
tipo = "Mouse"
pyautogui.write(tipo)

pyautogui.press('tab')
categoria = "1"
pyautogui.write(categoria)

pyautogui.press('tab')
preco_unitario ="25.95"
pyautogui.write(preco_unitario)

pyautogui.press('tab')
custo = "6.50"
pyautogui.write(custo)

pyautogui.press('tab')
OBS = ""
pyautogui.write(OBS)

pyautogui.press('tab')
pyautogui.press('enter')
# Passo 5: Repetir para todos os produtos


