#Exercício 1 do github

numeros = []
pares = 0
impares = 0


quantidade = int(input("Quantos números você quer digitar? "))


for i in range(quantidade):
     num = int(input("Digite um número: ")) 
     numeros.append(num)                   

for num in numeros:
    
     if num % 2 == 0:
         pares = pares + 1    
     else:
         impares = impares + 1 
         print("Total de pares:", pares)
         print("Total de ímpares:", impares)