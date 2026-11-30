# Dicionarios em python
# Utiliza uma associação de chave:valor

pessoa = {
    "nome": "José",
    "idade": 18,
    "cidade": "Cianorte",
    "profissao": "Analista"
}

# Acessando e exibindo valores de um dicionario
print("Nome:", pessoa["nome"])
print("Idade:", pessoa["idade"])
print("Cidade:", pessoa["cidade"])
print("Profissao:", pessoa["profissao"])

# Adicionando uma nova chave
pessoa["email"] = "jose@exemplo.com"
print("\nDicionario Atualizado:")
print(pessoa)

# Alterando a idade
pessoa["idade"] = 20
print("Nova idade:", pessoa["idade"])

print("\nVarrendo o dicionario:")
for chave, valor in pessoa.items():
    print(f"{chave}: {valor}")
