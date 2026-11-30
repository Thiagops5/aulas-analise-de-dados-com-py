# Mapa de calor (heatmap) com matriz de correlação
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sheet_id = "1OzVu_ZyAVuy_iX8TC48j411wNt_VyrxSbX9jtK3RCgo"
url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv"

df = pd.read_csv(url)

df_corr = df.corr(numeric_only=True)
sns.heatmap(df_corr, annot=True, cmap="coolwarm")
plt.tight_layout()
plt.show()
