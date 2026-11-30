# 1) Carregar o dataset dos valores dos imóveis.
# 2) Calcular as medidas de tendência central (média, mediana e moda).
# 3) Calcular as medidas de dispersão (variância e desvio padrão).
import statistics
import pandas as pd

sheet_id = "1OzVu_ZyAVuy_iX8TC48j411wNt_VyrxSbX9jtK3RCgo"
url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv"

df = pd.read_csv(url)

resultado_media = df["price"].mean()
print("Média do preço:", resultado_media)

resultado_mediana = df["price"].median()
print("Mediana do preço:", resultado_mediana)

resultado_moda = df["price"].mode().tolist()
print("Moda do preço:", resultado_moda)

resultado_variancia = statistics.variance(df["price"].dropna())
print("Variância do preço:", resultado_variancia)

resultado_desvio_padrao = statistics.stdev(df["price"].dropna())
print("Desvio padrão do preço:", resultado_desvio_padrao)
