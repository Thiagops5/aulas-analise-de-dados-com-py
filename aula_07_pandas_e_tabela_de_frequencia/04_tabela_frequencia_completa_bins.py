# Determinar a fronteira das classes e montar a tabela de frequencia completa
import numpy as np
import pandas as pd
from pydataset import data

df = data("iris")
df["Bins"] = pd.cut(df["Sepal.Length"], 8)

exemplo = pd.crosstab(index=df["Bins"], columns="count")

# Frequencia acumulada
exemplo["cumulative_freq"] = np.cumsum(exemplo["count"], axis=0)

# Percentual (frequencia relativa)
exemplo["percent"] = exemplo["count"] / sum(exemplo["count"])

# Percentual acumulado
exemplo["cumulative_per"] = np.cumsum(exemplo["percent"], axis=0)

print(exemplo)
