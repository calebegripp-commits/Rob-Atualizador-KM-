import pandas as pd
import os 

#caminho da planilha principal
arquivo_principal = "C:\\Users\\Operacional6\\Documents\\CONTROLE MANUTENCOES_EXCEL\\BD_DADOS\\BD_KM.xlsx"
df_principal = pd.read_excel(arquivo_principal)
#print(df_principal.head())

#caminho pasta dos contratos
pasta_contratos = "CONTRATOS_KM"

#loop nos arquivos dentro da pasta
for arquivo in os.listdir(pasta_contratos):
    if arquivo.endswith(".xlsx"):
        caminho_arquivo = os.path.join(pasta_contratos, arquivo)

#Lê o arquivo 
        df_contrato = pd.read_excel(caminho_arquivo)

#Juntar a planilha principal com a dos contratos pela "Placa"
        df_atualizado = df_contrato.merge(
            df_principal [["PLACA","KM FINAL CALCULADO"]],
            left_on= "Placa", #Coluna dos Contratos
            right_on= "PLACA", #Colunas Da planilha principal
            how= "left",
            suffixes= ("","_Novo") 
).drop(columns= ["PLACA"])
        

#Atualizar os valores na coluna "Km Atual(Preencher)"
        df_atualizado ["KmAtual(Preencher)"] = df_atualizado ["KM FINAL CALCULADO"]

#Converter para números inteiros(arrendodar se tiver decimal)
        df_atualizado ["KmAtual(Preencher)"] = (
        df_atualizado ["KmAtual(Preencher)"].round().astype("Int64")
)

# Remover a coluna criada 
        df_atualizado = df_atualizado.drop(columns = ["KM FINAL CALCULADO"])

#Salvar o arquivo 
        df_atualizado.to_excel(caminho_arquivo, index=False)
        print(f"[OK] KM atualizado no contrato: {arquivo}")

print("Processo finalizado com sucesso!")
