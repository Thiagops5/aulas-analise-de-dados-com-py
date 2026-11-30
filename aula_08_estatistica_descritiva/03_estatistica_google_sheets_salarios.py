# Atividade:
# Utilizar a planilha do Google Sheets para calcular a média, a mediana, a moda,
# a variância, o desvio padrão, mínimo e máximo do salário e do peso.
import statistics
import pandas as pd

# Pegar o id da planilha no link compartilhado
sheet_id = "1LrvB5f9KfgXY1oFw15FJ6Zve55FN57-J7hfAvRHZnuw"

# URL formatada para leitura em CSV
url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv"

# Carregar os dados no Pandas
df = pd.read_csv(url)

# Estatísticas do Salário
print("Salário:")
print("Média:", df["Salário"].mean())
print("Mediana:", df["Salário"].median())
print("Moda:", df["Salário"].mode().tolist())
print("Variância:", statistics.variance(df["Salário"].dropna()))
print("Desvio padrão:", statistics.stdev(df["Salário"].dropna()))
print("Mínimo:", df["Salário"].min())
print("Máximo:", df["Salário"].max())

# Estatísticas do Peso
print("\nPeso:")
print("Média:", df["Peso"].mean())
print("Mediana:", df["Peso"].median())
print("Moda:", df["Peso"].mode().tolist())
print("Variância:", statistics.variance(df["Peso"].dropna()))
print("Desvio padrão:", statistics.stdev(df["Peso"].dropna()))
print("Mínimo:", df["Peso"].min())
print("Máximo:", df["Peso"].max())
