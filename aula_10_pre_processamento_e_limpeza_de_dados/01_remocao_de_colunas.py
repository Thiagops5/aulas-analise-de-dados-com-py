# Remoção de colunas do dataset (latitude e longitude)
import pandas as pd

sheet_id = "1OzVu_ZyAVuy_iX8TC48j411wNt_VyrxSbX9jtK3RCgo"
url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv"

df = pd.read_csv(url)
df = df.drop(columns=["latitude", "longitude"])

print(df.head())
