#Exercício 2 de funções
def encontrar_maior():
  lista_numeros = []
  print("Digite os números (ou digite 'sair' para ver o resultado):")

  while True:
    entrada = input("Número: ")

    if entrada.lower() == "sair":
      break
    lista_numeros.append(float(entrada))

  if lista_numeros:
    maior = max(lista_numeros)
    print(f"\nOs números digitados foram: {lista_numeros}")
    print(f"O maior número é: {maior}")
  else:
    print("\nNenhum número foi digitado.")

encontrar_maior()