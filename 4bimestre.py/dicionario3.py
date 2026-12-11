pessoas = {}
menores = {}

while True:
    cpf = input("CPF (0 para sair): ")
    if cpf == "0":
        break
    nome = input("Nome: ")
    idade = int(input("Idade: "))
    pessoas[cpf] = (nome, idade)

for cpf, (nome, idade) in list(pessoas.items()):
    if idade < 18:
        menores[cpf] = (nome, idade)
        del pessoas[cpf]

print("Maiores:", pessoas)
print("Menores:", menores)