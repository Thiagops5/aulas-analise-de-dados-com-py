# Criar um programa em Python em que é dada uma lista de 10 produtos.
# O programa deverá sortear um item desta lista.
import random

lista_produtos = [
    "bandeja", "panela", "bacia", "tupperware", "tampa",
    "chinelo", "roupa", "camiseta", "ratoeira", "cadeira"
]

produto_escolhido = random.choice(lista_produtos)
print("O produto escolhido é:", produto_escolhido)
