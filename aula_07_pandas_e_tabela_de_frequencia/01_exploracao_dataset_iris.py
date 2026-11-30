# Exploração inicial do dataset iris com pandas e pydataset
from pydataset import data

df = data("iris")

# Exibir as 7 primeiras linhas
print(df.head(7))

# Exibir informações gerais das colunas e tipos
print()
df.info()
