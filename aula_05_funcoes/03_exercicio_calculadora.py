# Criar um programa que solicita ao usuario o tipo de operacao
# (soma, subtracao, multiplicacao, divisao) e dois numeros para realizar a operacao.

def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    if b == 0:
        return "Erro: Não é possível dividir por zero."
    return a / b

def calculadora():
    print("Calculadora Simples")
    print("Escolha a operação que deseja realizar:")
    print("1 - Soma (+)")
    print("2 - Subtração (-)")
    print("3 - Multiplicação (*)")
    print("4 - Divisão (/)")

    operacao = input("\nDigite o número da operação ou o símbolo (+, -, *, /): ").strip()

    if operacao in ["1", "2", "3", "4", "+", "-", "*", "/"]:
        try:
            num1 = float(input("Digite o primeiro número: ").replace(",", "."))
            num2 = float(input("Digite o segundo número: ").replace(",", "."))
        except ValueError:
            print("Erro: Entrada inválida. Por favor, digite apenas números.")
            return

        if operacao == "1" or operacao == "+":
            resultado = soma(num1, num2)
            print(f"\nResultado: {num1} + {num2} = {resultado}")
        elif operacao == "2" or operacao == "-":
            resultado = subtracao(num1, num2)
            print(f"\nResultado: {num1} - {num2} = {resultado}")
        elif operacao == "3" or operacao == "*":
            resultado = multiplicacao(num1, num2)
            print(f"\nResultado: {num1} * {num2} = {resultado}")
        elif operacao == "4" or operacao == "/":
            resultado = divisao(num1, num2)
            print(f"\nResultado: {num1} / {num2} = {resultado}")
    else:
        print("\nErro: Operação inválida. Tente novamente.")

calculadora()
