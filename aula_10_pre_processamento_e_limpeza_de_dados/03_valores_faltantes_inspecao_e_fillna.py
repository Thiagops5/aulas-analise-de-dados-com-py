# Verificação e preenchimento de valores faltantes (isnull e fillna)
import pandas as pd

sheet_id = "1OzVu_ZyAVuy_iX8TC48j411wNt_VyrxSbX9jtK3RCgo"
url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv"

df = pd.read_csv(url)

# Contar valores nulos por coluna
print("Valores nulos antes:")
print(df.isnull().sum())

# Preencher com a média
df_media = df.copy()
df_media["reviews_per_month"] = df_media["reviews_per_month"].fillna(df_media["reviews_per_month"].mean())
print("\nNulos em reviews_per_month após média:", df_media["reviews_per_month"].isnull().sum())

# Preencher com a moda (valor mais comum)
df_moda = df.copy()
df_moda["reviews_per_month"] = df_moda["reviews_per_month"].fillna(df_moda["reviews_per_month"].mode()[0])
print("Nulos em reviews_per_month após moda:", df_moda["reviews_per_month"].isnull().sum())

# Preencher com valor fixo (10)
df_fixo = df.copy()
df_fixo["reviews_per_month"] = df_fixo["reviews_per_month"].fillna(10)
print("Nulos em reviews_per_month após valor 10:", df_fixo["reviews_per_month"].isnull().sum())
