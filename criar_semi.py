#Dados Semiestruturados

import pandas as pd

dados_planilha = {
    "nome":["Fernando","Ana", "Alefe"],
    "idade":[20, 19, 30],
    "cidade":["Lindoya", "Caçapava", "Uberaba"]
}

df_json = pd.DataFrame(dados_planilha)

df_json.to_json("DadosSemi.json", orient="records", lines=False)