# Tuplas: conteúdo não pode ser alterado
import random

relacao_cores = ("verde", "amarelo", "azul", "branco")
print("A relação de cores é:", relacao_cores)

cor_selecionada = relacao_cores[2]
print("A cor selecionada é:", cor_selecionada)

indice_branco = relacao_cores.index("branco")
print("O indice do branco é:", indice_branco)

# Realizar o sorteio de uma cor presente na tupla
cor_sorteada = random.choice(relacao_cores)
print("A cor sorteada é:", cor_sorteada)
