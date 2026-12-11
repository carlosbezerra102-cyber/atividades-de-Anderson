#exercício 4
numeros = []
def filtrar_pares(lista):
  return [num for num in lista if num % 2 == 0]

print("Digite os números inteiros (ou 'sair' para ver os pares):")

while True:
    entrada = input("Número: ")
    if entrada == "sair":
        break
    numeros.append(int(entrada))



resultado = filtrar_pares(numeros)

print(f"Números pares: {resultado}")