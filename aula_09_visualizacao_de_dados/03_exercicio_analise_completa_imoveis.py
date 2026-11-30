# 1) Carregar o dataset dos valores dos imóveis. Em relação ao preço (price):
# 2) Calcular as medidas de tendência central (média, mediana e moda).
# 3) Calcular as medidas de dispersão (variância e desvio padrão).
# 4) Montar o gráfico de bolhas (pairplot).
# 5) Descrever a relação entre as variáveis do gráfico de bolhas.
# 6) Montar o gráfico de calor (heatmap).
# 7) Descrever as características do gráfico de calor.
import statistics
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sheet_id = "1OzVu_ZyAVuy_iX8TC48j411wNt_VyrxSbX9jtK3RCgo"
url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv"
df = pd.read_csv(url)

media = df["price"].mean()
print("Média do preço:", media)

mediana = df["price"].median()
print("Mediana do preço:", mediana)

moda = df["price"].mode().tolist()
print("Moda do preço:", moda)

variancia = statistics.variance(df["price"].dropna())
print("Variância do preço:", variancia)

desvio_padrao = statistics.stdev(df["price"].dropna())
print("Desvio padrão do preço:", desvio_padrao)

# 5) Relação no pairplot: a maioria dos imóveis tem preços baixos (mediana 45),
# com poucos valores muito altos puxando a média e o desvio padrão para cima.
# Não há relação linear forte entre preço, número de reviews e disponibilidade.

# 7) Características do mapa de calor: a diagonal principal é sempre 1 (variável com ela mesma).
# As correlações mais fortes aparecem entre number_of_reviews e reviews_per_month,
# enquanto price tem correlação bem baixa com as outras colunas numéricas.

sns.pairplot(df, vars=["price", "number_of_reviews", "availability_365"])

plt.figure(figsize=(10, 7))
df_corr = df.corr(numeric_only=True)
sns.heatmap(df_corr, annot=True, fmt=".2f", cmap="coolwarm")
plt.tight_layout()
plt.show()
