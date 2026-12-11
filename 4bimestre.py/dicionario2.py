principal = {}
backup = {}

while True:
    chave = input("Chave (0 para sair): ")
    if chave == "0":
        break
    valor = input("Valor: ")

    principal[chave] = valor
    backup[chave] = valor

    if len(principal) == 5:
        print("Principal cheio:", principal)
        principal.clear()