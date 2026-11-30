# Criar uma lista de participantes para um churrasco.
# Os participantes devem ser inseridos atraves do teclado.
# Sera sorteado um organizador que vai organizar mas nao vai pagar o churrasco.
# Retirar o organizador da lista e imprimir a quantidade total de participantes.
import random

lista_churrasco = []

print("Cadastro do churrasco")
print("Quando quiser parar, digite 'acabou'")

while True:
    nome = input("Digite o nome do colega: ").strip()
    if nome.lower() == "acabou":
        break
    if nome:
        lista_churrasco.append(nome)

if lista_churrasco:
    # Sorteia alguém da lista
    organizador = random.choice(lista_churrasco)
    print("O organizador e que tambem não vai pagar nada é:", organizador)

    lista_churrasco.remove(organizador)
    print(f"Quantidade de pessoas que vai, tirando o organizador: {len(lista_churrasco)}")
else:
    print("Nenhum participante foi cadastrado.")
