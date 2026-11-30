# Criar um programa em python que lê o valor da temperatura e umidade.
# Dependendo dos valores, dizer se a temperatura e umidade é ideal para o
# cultivo de cogumelos champignon.

temperatura = float(input("Digite a temperatura: ").replace(",", "."))
umidade = float(input("Digite a umidade: ").replace(",", "."))

if 20 <= temperatura <= 30 and 60 <= umidade <= 80:
    print("Temperatura e umidade ideal para o cultivo de champignon")
else:
    print("Temperatura e umidade não ideal para o cultivo de champignon")
