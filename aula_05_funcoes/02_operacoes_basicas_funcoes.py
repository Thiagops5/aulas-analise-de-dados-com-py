# Criar um programa que solicita dois valores para o usuario, e utilize as funcoes
# de soma, subtracao, multiplicacao e divisao e imprima o resultado na tela.

def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Nao da para dividir por zero."
    return a / b

# Solicitar os valores ao usuário
try:
    valor1 = float(input("Digite o primeiro valor: ").replace(",", "."))
    valor2 = float(input("Digite o segundo valor: ").replace(",", "."))

    # Realizar as operações e imprimir os resultados
    print(f"\nResultados das operações para {valor1} e {valor2}:")
    print(f"Soma: {somar(valor1, valor2)}")
    print(f"Subtração: {subtrair(valor1, valor2)}")
    print(f"Multiplicação: {multiplicar(valor1, valor2)}")
    print(f"Divisão: {dividir(valor1, valor2)}")
except ValueError:
    print("Entrada inválida. Por favor, digite números.")
