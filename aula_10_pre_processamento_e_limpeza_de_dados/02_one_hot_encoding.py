# One-Hot Encoding com pd.get_dummies
import pandas as pd

sheet_id = "1OzVu_ZyAVuy_iX8TC48j411wNt_VyrxSbX9jtK3RCgo"
url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv"

df = pd.read_csv(url)

# Sem drop_first
df_dummies = pd.get_dummies(df, columns=["neighbourhood_group", "neighbourhood"])
for col in df_dummies.columns[:20]:
    print(col)
print("Total de colunas (drop_first=False):", len(df_dummies.columns))

# Com drop_first=True (evita coluna redundante)
df_dummies_drop = pd.get_dummies(df, columns=["neighbourhood_group", "neighbourhood"], drop_first=True)
print("Total de colunas (drop_first=True):", len(df_dummies_drop.columns))
