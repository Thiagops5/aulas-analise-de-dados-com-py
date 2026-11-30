# Gráfico de dispersão múltipla (pairplot / gráfico de bolhas)
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sheet_id = "1OzVu_ZyAVuy_iX8TC48j411wNt_VyrxSbX9jtK3RCgo"
url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv"

df = pd.read_csv(url)

sns.pairplot(df, vars=["price", "number_of_reviews", "availability_365"])
plt.show()
