# Medidas de dispersão (amplitude, variância e desvio padrão)
import statistics
import pandas as pd
from pydataset import data

# Amplitude no dataset iris
df_iris = data("iris")
amplitude = max(df_iris["Sepal.Length"]) - min(df_iris["Sepal.Length"])
print("Amplitude de Sepal.Length:", amplitude)

# Média, variância e desvio padrão em uma lista
dados = {"Lista": [80, 40, 20, 60, 50, 70, 30, 50, 60, 90]}
df = pd.DataFrame(dados)

media = statistics.mean(df["Lista"])
print("A média é:", media)

variancia = statistics.variance(df["Lista"])
print("A variância é:", variancia)

desvio_padrao = statistics.stdev(df["Lista"])
print("O desvio padrão é:", desvio_padrao)
