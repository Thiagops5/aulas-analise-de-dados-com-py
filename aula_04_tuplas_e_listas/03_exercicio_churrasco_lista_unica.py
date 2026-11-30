# Sorteio do organizador do churrasco (nomes separados por vírgula)
import random

participantes_nomes = input("Digite os nomes dos participantes separados por vírgula: ")
participantes = [nome.strip() for nome in participantes_nomes.split(",") if nome.strip()]

if participantes:
    print(f"\nLista de participantes: {participantes}")
    organizador = random.choice(participantes)
    print(f"O organizador do churrasco é: {organizador}, ele não vai pagar")
    participantes.remove(organizador)
    print(f"Quantidade de participantes após a retirada do organizador: {len(participantes)}")
else:
    print("Nenhum participante foi adicionado à lista.")
