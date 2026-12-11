

agenda = {}

while True:
    cpf = input("CPF (digite 0 para sair): ").strip()
    if cpf == "0":
        break
        
    nome = input("Nome: ")
    idade = input("Idade: ")
    celular = input("telefone: ")
    
    agenda[cpf] = [nome, idade, celular]

print("\nAgenda:")
for cpf, dados in agenda.items():
    print(f"CPF:{cpf}: nome:{dados[0]}-idade:{dados[1]}-telefone:{dados[2]}")