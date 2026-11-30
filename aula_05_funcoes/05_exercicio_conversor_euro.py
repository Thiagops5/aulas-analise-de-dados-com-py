# Incrementar o programa anterior para realizar a conversão de Real para Euro
# e de Euro para Real usando funções.

def converter_real_para_euro(quantidade_reais, cotacao_euro):
    return quantidade_reais / cotacao_euro

def converter_euro_para_real(quantidade_euros, cotacao_euro):
    return quantidade_euros * cotacao_euro

def iniciar_conversor():
    print("Conversor Real e Euro")
    print("1 - Converter Real (R$) para Euro (€)")
    print("2 - Converter Euro (€) para Real (R$)")

    opcao = input("Selecione a opção desejada (1 ou 2): ").strip()

    if opcao not in ["1", "2"]:
        print("\nOpção inválida! Execute o programa novamente e escolha 1 ou 2.")
        return

    try:
        cotacao = float(input("\nDigite a cotação do euro hoje: ").replace(",", "."))
        quantidade = float(input("Digite a quantidade de dinheiro para conversão: ").replace(",", "."))

        if cotacao <= 0 or quantidade < 0:
            print("\nErro: os valores devem ser maiores que zero e não podem ser negativos.")
            return

        if opcao == "1":
            resultado = converter_real_para_euro(quantidade, cotacao)
            print(f"Resultado: R$ {quantidade:.2f} equivalem a € {resultado:.2f}")
        elif opcao == "2":
            resultado = converter_euro_para_real(quantidade, cotacao)
            print(f"Resultado: € {quantidade:.2f} equivalem a R$ {resultado:.2f}")
    except ValueError:
        print("\nErro: Por favor, digite apenas números válidos.")

iniciar_conversor()
