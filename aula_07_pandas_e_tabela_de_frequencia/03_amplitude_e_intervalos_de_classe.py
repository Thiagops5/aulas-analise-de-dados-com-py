# Amplitude e intervalos de classe (bins) no dataset iris
import pandas as pd
from pydataset import data

df = data("iris")

# Amplitude total e largura de cada uma das 8 classes
amplitude = max(df["Sepal.Length"]) - min(df["Sepal.Length"])
largura_classe = amplitude / 8

print("Amplitude:", amplitude)
print("Largura da classe (8 classes):", largura_classe)

# Dividir a coluna Sepal.Length em 8 faixas
df["Bins"] = pd.cut(df["Sepal.Length"], 8)
print(df.head(10))
