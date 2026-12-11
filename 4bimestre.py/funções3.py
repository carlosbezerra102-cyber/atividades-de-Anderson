def soma_imposto():
  
  taxa = float(input("Digite a porcentagem do imposto: "))
  custo = float(input("Digite o custo do item: R$ "))
  
  return custo + (custo * (taxa / 100))


preco_final = soma_imposto()

print(f"Preço final com imposto: R$ {preco_final:.2f}")