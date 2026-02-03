import pyautogui
import time
import os

def clicar_imagem(imagem, descricao="", tentativas=5, espera=2, conf=0.9):
    for i in range(tentativas):
        local = pyautogui.locateCenterOnScreen(imagem, confidence=conf)
        if local:
            pyautogui.click(local)
            print(f"Cliquei em {descricao}")
            return True
        else:
            print(f"Tentativa {i+1}: Não encontrei {descricao}")
            time.sleep(espera)
    return False

# Abre o sistema
arquivo_principal = "C:\\InfoSistemas\\CR_Ribal11\\Locadoras.exe"
os.startfile(arquivo_principal)
time.sleep(10)

# Faz login
clicar_imagem("Botao_login.png", "Botão login")
clicar_imagem("Selecao_login.png", "Seleção do Login")
clicar_imagem("Campo_Senha.png", "Campo Senha")

senha_do_usuario = "2311"
pyautogui.typewrite(senha_do_usuario)
clicar_imagem("Botao_OK_login.png", "Botão do Login")
time.sleep(40)

#Abrir Janela Atualizar Km de Veículos em Contratos
clicar_imagem("Aba_locacao.png", "Aba Locações")
time.sleep(3)
clicar_imagem("Atualizar_Km_Veiculos.png", "Atualizar km de Veículos")
time.sleep(3)

#Loop nos arquivos da pasta 
pasta_contratos = "CONTRATOS_KM"
for arquivo in os.listdir(pasta_contratos):
    if arquivo.endswith(".xlsx"):
        caminho_arquivo = os.path.join(pasta_contratos, arquivo)
        print("Processando: ", caminho_arquivo)

        #Abrir janela Atualizar Hodômetro de Veículos
        clicar_imagem("Botao_velocimetro.png", "Ícone do velocímetro")
        time.sleep(2)
        clicar_imagem("Pasta_procurar_planilhas.png", "Pasta procurar planilhas")
        time.sleep(2)
        clicar_imagem("Ok_mensagemRestrictions.png", "Botão OK")

        #Colar caminho da pasta no Locavia 
        pyautogui.hotkey("ctrl","l")
        time.sleep(2)
        caminho_pasta = caminho_arquivo
        pyautogui.typewrite(caminho_pasta)
        pyautogui.press("enter")
        time.sleep(5)

        










