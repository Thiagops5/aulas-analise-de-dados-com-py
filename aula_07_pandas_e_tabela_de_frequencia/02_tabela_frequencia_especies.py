# Criar uma tabela de frequencia com a coluna Species do dataset iris
import pandas as pd
from pydataset import data

df = data("iris")
exemplo = pd.crosstab(index=df["Species"], columns="Ocorrencias")

# Adicionar uma coluna de proporção
exemplo["prop"] = exemplo["Ocorrencias"] / sum(exemplo["Ocorrencias"])
print(exemplo)
