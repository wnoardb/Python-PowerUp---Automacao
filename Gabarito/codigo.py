import pyautogui
import time

pyautogui.PAUSE = 0.5
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

# Entrar no Sistema da Empresa
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

pyautogui.write(link)
pyautogui.press("enter")
# Pausa pro site carregar
time.sleep(3)

# Logar no Sistema da Empresa
pyautogui.click(1275, y=354)
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press("tab")
pyautogui.write("sua senha")
pyautogui.press("tab")
pyautogui.press("enter")
# Pausa para passar para o botão
time.sleep(4)

pyautogui.click(x=1616, y=380)

#Abrindo a base de dados
# Utilizando biblioteca pandas
import pandas

tabela = pandas.read_csv("produtos.csv")
print(tabela)

for linha in tabela.index:
    # Cadastrar Produto 1 produto
    pyautogui.click(x=1279, y=252)
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")

    # marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")

    # tipo
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")

    # categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    # preco
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")

    #Custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    #Obs
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
       pyautogui.write(obs)
    pyautogui.press("tab") # passar para o botao enviar

    pyautogui.press("enter")# botão enviar

    pyautogui.scroll(5000) # scroll para cima para cadastrar o próximo produto

#Passo 5 fazer isso se repetir para os outros produtos da base de dados



