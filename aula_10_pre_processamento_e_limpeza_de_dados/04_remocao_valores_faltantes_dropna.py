# Remover linhas com valores faltantes usando dropna
import pandas as pd

sheet_id = "1OzVu_ZyAVuy_iX8TC48j411wNt_VyrxSbX9jtK3RCgo"
url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv"

df = pd.read_csv(url)
print("Linhas antes:", len(df))

df = df.dropna(axis=0, how="any")
print("Linhas depois:", len(df))
print("\nValores nulos após dropna:")
print(df.isnull().sum())
