# Criar um programa em que o usuário seleciona se a conversão será de real para dólar
# ou dólar para real. O programa deve solicitar a cotação da moeda e a quantidade
# de dinheiro e fornecer o resultado da conversão usando funções.

def converter_real_para_dolar(quantidade_reais, cotacao_dolar):
    return quantidade_reais / cotacao_dolar

def converter_dolar_para_real(quantidade_dolares, cotacao_dolar):
    return quantidade_dolares * cotacao_dolar

def iniciar_conversor():
    print("1 - Converter Real (R$) para Dólar (US$)")
    print("2 - Converter Dólar (US$) para Real (R$)")

    opcao = input("Selecione a opção (1 ou 2): ").strip()

    if opcao not in ["1", "2"]:
        print("\nOpção inválida! Escolha 1 ou 2.")
        return

    try:
        cotacao = float(input("\nDigite a cotação do dólar: ").replace(",", "."))
        quantidade = float(input("Digite a quantidade de dinheiro para conversão: ").replace(",", "."))

        if cotacao <= 0 or quantidade < 0:
            print("\nErro: A cotação tem que ser maior que zero e o valor não pode ser negativo.")
            return

        if opcao == "1":
            resultado = converter_real_para_dolar(quantidade, cotacao)
            print(f"Resultado: R$ {quantidade:.2f} equivalem a US$ {resultado:.2f}")
        elif opcao == "2":
            resultado = converter_dolar_para_real(quantidade, cotacao)
            print(f"Resultado: US$ {quantidade:.2f} equivalem a R$ {resultado:.2f}")
    except ValueError:
        print("\nErro: Por favor, digite apenas valores numéricos válidos.")

iniciar_conversor()
