# Função random
import random

numero = random.random()
print("O valor do numero random é:", numero)

numero_maior = numero * 100
print(numero_maior)

# Gerar um numero random entre 0 e 9 inclusive
numero_int = random.randint(0, 9)
print(numero_int)

# Escolher um elemento aleatorio
rota_escolhida = random.choice(["rota1", "rota2", "rota3"])
print("A rota escolhida é:", rota_escolhida)
