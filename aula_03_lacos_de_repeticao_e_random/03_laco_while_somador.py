# While com somador

situacao = "N"
somador = 0

while situacao == "N":
    numero = float(input("Entre com um valor: ").replace(",", "."))
    somador = somador + numero
    print("O valor do somador é:", somador)
    situacao = input("Deseja encerrar [S/N]? ").strip().upper()
