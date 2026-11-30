# Criar um programa em Python em que o usuário entra com 5 pessoas e 5 produtos.
# O programa irá sortear uma pessoa e um produto.
import random

lista_nomes = []
for i in range(1, 6):
    nome = input(f"Entre com o nome {i}: ")
    lista_nomes.append(nome)

lista_produtos = []
for i in range(1, 6):
    produto = input(f"Entre com o produto {i}: ")
    lista_produtos.append(produto)

nome_escolhido = random.choice(lista_nomes)
produto_escolhido = random.choice(lista_produtos)

print("O nome escolhido é:", nome_escolhido, "e o produto escolhido é:", produto_escolhido)
