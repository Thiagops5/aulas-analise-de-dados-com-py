# Listas
lista_candidatos = ["João", "Maria", "José"]
print("A lista de candidatos é:", lista_candidatos)

# Excluir item pelo indice
del lista_candidatos[0]
print("A lista de candidatos é:", lista_candidatos)

# Adicionar item a lista
lista_candidatos.append(input("Digite o nome do candidato: "))
print("A lista de candidatos é:", lista_candidatos)

# Ordenar itens da lista
lista_candidatos.sort(key=str.lower)
print("A lista ordenada é:", lista_candidatos)
print("O tamanho da lista é:", len(lista_candidatos))
print("Os candidatos na posição 1 e 2 são:", lista_candidatos[1:3])

# Inserir o candidato em uma posição especifica
lista_candidatos.insert(1, "Ana")
print("A lista atualizada é:", lista_candidatos)

# Remover o candidato pelo nome
lista_candidatos.remove("Ana")
print("A lista atualizada é:", lista_candidatos)
