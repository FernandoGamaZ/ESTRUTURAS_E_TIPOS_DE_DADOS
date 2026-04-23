#Dados Estruturados

#Criação de arquivos estruturados

# pip install pandas

#pip install openpyxl

import pandas as pd

#Estrutura Dicionário
dados_planilha = {
    "nome":["Fernando","Ana", "Alefe"],
    "idade":[20, 19, 30],
    "cidade":["Lindoya", "Caçapava", "Uberaba"]
}

df_planilha = pd.DataFrame(dados_planilha)

print(df_planilha)


with pd.ExcelWriter("dadosEstruturados.xlsx") as writer:
    df_planilha.to_excel(writer, sheet_name= "Planilha Estruturada", index = False)