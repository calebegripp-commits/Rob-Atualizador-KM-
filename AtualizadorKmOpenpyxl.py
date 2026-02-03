import pandas as pd
import os
from openpyxl import load_workbook

# Caminho da planilha principal
arquivo_principal = "C:\\Users\\Operacional6\\Documents\\CONTROLE MANUTENCOES_EXCEL\\BD_DADOS\\BD_KM.xlsx"
df_principal = pd.read_excel(arquivo_principal)

# Criar dicionário {placa: km}
km_dict = dict(zip(
    df_principal["PLACA"], 
    df_principal["KM FINAL CALCULADO"].round().astype(int)
))
#print(km_dict)

#Caminho da pasta contratos 
pasta_contratos = "CONTRATOS_KM"

#Loop nos aquivos Pasta Contratos 
for arquivo in os.listdir(pasta_contratos):
    if arquivo.endswith(".xlsx"):
        caminho_arquivo  = os.path.join(pasta_contratos, arquivo)
        #print(caminho_arquivo)

        #Abrir o arquivo contrato com openpyxl
        wb = load_workbook(caminho_arquivo)
        ws = wb["relaçãofinal"] 
        
        #Ler o cabeçalho 
        header = [cell.value for cell in next(ws.iter_rows(min_row=1, max_row=1))]
        col_placa = header.index("Placa") + 1 
        col_Km = header.index("KmAtual(Preencher)") + 1 #Transformando os índices no padrão do Excel

        #Atualizar os valores 
        for row in ws.iter_rows(min_row=2, max_row=ws.max_row):
            placa = row[col_placa-1].value
            if placa in km_dict:
                row[col_Km-1].value = km_dict[placa]
            
        #Salvar no mesmo arquivo sem alterar estrutura 
        wb.save(caminho_arquivo)
        print(f"[ok] Km atualizado no contrato: {arquivo}")
print("Processo finalizado com sucesso!")



        


     


