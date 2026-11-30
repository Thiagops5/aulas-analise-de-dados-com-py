# Criar um programa em python que pede para o usuario as informações para
# calcular a area de um triangulo. Os valores inseridos pelo usuario e o
# resultado deverão ser impressos na tela.
import math

lado1 = float(input("Digite o valor do primeiro lado: ").replace(",", "."))
lado2 = float(input("Digite o valor do segundo lado: ").replace(",", "."))
lado3 = float(input("Digite o valor do terceiro lado: ").replace(",", "."))

print(f"Lados informados: {lado1}, {lado2} e {lado3}")

# Verifica se os lados formam um triangulo valido
if lado1 + lado2 > lado3 and lado1 + lado3 > lado2 and lado2 + lado3 > lado1:
    # Formula de Heron
    s = (lado1 + lado2 + lado3) / 2
    area = math.sqrt(s * (s - lado1) * (s - lado2) * (s - lado3))
    print(f"A área do triângulo é: {area:.2f}")
else:
    print("Os valores informados não formam um triângulo válido.")
