# Questionário de revisão sobre limpeza e pré-processamento de dados
import pandas as pd

sheet_id = "1OzVu_ZyAVuy_iX8TC48j411wNt_VyrxSbX9jtK3RCgo"
url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv"
df = pd.read_csv(url)

# 1. Qual o comando para obter os valores faltantes no dataset?
print("1) Valores faltantes no dataset:")
print(df.isnull().sum())

# 2. Qual o comando para substituir os valores faltantes pela média?
df_media = df.copy()
df_media["reviews_per_month"] = df_media["reviews_per_month"].fillna(df_media["reviews_per_month"].mean())
print("\n2) Nulos após preencher pela média:", df_media["reviews_per_month"].isnull().sum())

# 3. Qual o comando para substituir os valores faltantes com os valores mais comuns (moda)?
df_moda = df.copy()
df_moda["reviews_per_month"] = df_moda["reviews_per_month"].fillna(df_moda["reviews_per_month"].mode()[0])
print("3) Nulos após preencher pela moda:", df_moda["reviews_per_month"].isnull().sum())

# 4. Qual o comando para substituir os valores faltantes com o numero 10?
df_10 = df.copy()
df_10["reviews_per_month"] = df_10["reviews_per_month"].fillna(10)
print("4) Nulos após preencher com 10:", df_10["reviews_per_month"].isnull().sum())

# 5. Por que após rodar o comando, o campo reviews_per_month é zero?
# Quando rodamos df.isnull().sum(), ele mostra a quantidade de valores faltantes (nulos),
# não os dados em si. Como o fillna (ou dropna) resolveu os valores vazios da coluna,
# a soma de valores faltantes passa a ser 0.

# 6. Qual o comando para remover as linhas com valores faltantes?
df_sem_nulos = df.dropna(axis=0, how="any")
print("6) Linhas restantes após dropna:", len(df_sem_nulos))

# 7. O que faz o One-Hot Encoding no dataset utilizado?
# Ele transforma colunas de texto categóricas (como neighbourhood_group e neighbourhood)
# em várias colunas binárias (True/False ou 0/1), uma para cada bairro/região,
# permitindo usar essas informações em cálculos e modelos de Machine Learning.
df_encoded = pd.get_dummies(df, columns=["neighbourhood_group", "neighbourhood"], drop_first=True)
print("7) Total de colunas após One-Hot Encoding:", len(df_encoded.columns))
