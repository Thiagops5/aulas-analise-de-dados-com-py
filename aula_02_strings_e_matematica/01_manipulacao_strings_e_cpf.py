# Exercicio:
# Criar um programa em python que lê o seu nome e depois o sobrenome.
# Imprimir o nome composto.
# Ler o seu cpf e imprimir na tela.
# Obter e imprimir a quantidade de caracteres no cpf.
# Converter o nome composto para maiusculo e imprimir na tela.
# Ler somente o segundo nome da variavel nome composto e imprimir na tela.

nome = input("Digite seu nome: ")
sobrenome = input("Digite seu sobrenome: ")
nome_composto = nome + " " + sobrenome
print("Nome composto:", nome_composto)

cpf = input("Digite seu cpf: ")
print("CPF:", cpf)

qtd_caracteres = len(cpf)
print("Quantidade de caracteres:", qtd_caracteres)

nome_maiusculo = nome_composto.upper()
print("Nome em maiúsculo:", nome_maiusculo)

segundo_nome = nome_composto.split()[1]
print("Segundo nome:", segundo_nome)
