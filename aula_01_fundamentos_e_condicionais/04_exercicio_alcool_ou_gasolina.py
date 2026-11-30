# Criar um programa em python em que o usuario entra com o valor
# do alcool e da gasolina.
# Na saida o sistema deve dizer se compensa utilizar alcool ou gasolina.

gasolina = float(input("Digite o valor da gasolina: ").replace(",", "."))
alcool = float(input("Digite o valor do alcool: ").replace(",", "."))

if gasolina <= 0 or alcool <= 0:
    print("Os valores precisam ser maiores que zero.")
else:
    proporcao = alcool / gasolina
    if proporcao >= 0.7:
        print("Compensa utilizar gasolina")
    else:
        print("Compensa utilizar alcool")
