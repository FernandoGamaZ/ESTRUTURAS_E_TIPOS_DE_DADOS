import pandas as pd 
import os

df_excel = pd.read_excel("dadosEstruturados.xlsx", sheet_name= "Planilha Estruturada")

print(df_excel)

