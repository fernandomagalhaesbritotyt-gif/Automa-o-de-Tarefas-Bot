import pyautogui
import time


# ==== Primeiro passo 1: ==== #
pyautogui.PAUSE = 2 #Ter a pausa de 2 segundo para cada comando
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login" # esse link vai receber essa URL

pyautogui.press("win") #aperta a tecla windows 
pyautogui.write("google chrome") #Escreve chrome
pyautogui.press("enter") # aperta a tecla enter

time.sleep(2) # Aqui ele vai ter a pausa de 2 segundo para cada comando

pyautogui.write(link) # Aqui vai escrever no chrome a URL
pyautogui.press("enter") # aperta a tecla enter 

time.sleep(4) # Aqui ele vai ter a pausa de 4 segundo para cada comando

# ==== Segundo passo 2: ==== #
pyautogui.click(x=565, y=469) # possição do mmause no email 
pyautogui.write("gatinho.comURlkkkkknossa") # email

pyautogui.click(x=790, y=565) # aperta a tecla enter na senha 
pyautogui.write("gatinho.comURlkkkkknossa") # senha
pyautogui.press("tab") # passar para o botão 
pyautogui.press("enter") # aperta a tecla enter  

time.sleep(4) # Aqui ele vai ter a pausa de 4 segundo para cada comando

# ==== treceiro passo 3: ==== # abrir a base de dados (importar o arquuivo)
import pandas

tabela = pandas.read_csv("produtos.csv")
print(tabela)

# ==== Quarto passo 4: ==== #

for linha in tabela.indexLogitech   :

    pyautogui.click(x=558, y=345) #clicar no campo do codigo

    # Codigo
    codigo = str(tabela.loc[linha, "codigo"])

    pyautogui.write("MOL0000251")
    pyautogui.press("tab") # passar para o proximo campo

    #Marca
    marca = str(tabela.loc[linha, "marca"])

    pyautogui.write("Logitech")
    pyautogui.press("tab") # passar para o proximo campo

    #Tipo
    tipo = str(tabela.loc[linha, "tipo"])

    pyautogui.write("Mouse")
    pyautogui.press("tab") # passar para o proximo campo

    #Categoria
    categoria = str(tabela.loc[linha, "categoria"])

    pyautogui.write(categoria)
    pyautogui.press("tab") # passar para o proximo campo

    #Preço
    preco_unitario = str(tabela.loc[linha, "preco_unitario"])

    pyautogui.write(preco_unitario)
    pyautogui.press("tab") # passar para o proximo campo

    #Custo
    custo = str(tabela.loc[linha, "custo"])

    pyautogui.write(custo)
    pyautogui.press("tab") # passar para o proximo campo

    #Obs
    obs = str(tabela.loc[linha, "obs"]) 
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab") # passar o botão enviar

    pyautogui.press("enter")
    pyautogui.scroll(5000)

# ==== Quinto passo 5: ==== #
# usepython