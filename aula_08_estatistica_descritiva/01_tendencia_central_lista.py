# Medidas de tendência central (média, mediana e moda)
import pandas as pd

data = {"Lista": [13, 42, 25, 66, 82, 67, 47, 59, 16, 66, 56, 23, 66, 78, 66, 23, 12, 99, 87, 55]}
df = pd.DataFrame(data)

media = df["Lista"].mean()
print("A média é:", media)

mediana = df["Lista"].median()
print("A mediana é:", mediana)

moda = df["Lista"].mode()
print("A moda é:", moda.tolist())
