


from random import choice

compradores = []

while True:
    nome = input("Nome do comprador (ou 'sair' para sortear): ")
    if nome == 'sair':
        break
    compradores.append(nome)

ganhador = choice(compradores)
print("Ganhador(a):", ganhador)
