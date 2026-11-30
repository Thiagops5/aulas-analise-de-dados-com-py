# Cadastro de ficha de veiculo usando dicionario

modelo = input("Qual o modelo: ")
marca = input("Qual a marca: ")
ano = input("Qual o ano: ")
cor = input("Qual é a cor: ")
preco = input("Qual o preço: ")
placa = input("Qual é a placa: ")
combustivel = input("Qual o combustivel: ")
descricao = input("Qual é a descricao do veiculo: ")

veiculo = {
    "modelo": modelo,
    "marca": marca,
    "ano": ano,
    "cor": cor,
    "preco": preco,
    "placa": placa,
    "combustivel": combustivel,
    "descricao": descricao
}

print("\nFicha do veiculo:")
for chave, valor in veiculo.items():
    print(f"{chave}: {valor}")
