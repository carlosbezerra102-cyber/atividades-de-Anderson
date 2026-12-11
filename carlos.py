#atividade 3/4

n=int(input("digite o numero:"))
contador=0

while contador<=n:
 print(contador)
 contador=contador+1

#questão 2

x1=int(input("digite um numero:"))
x2= int(input("digite outro numero:"))
for i in range (x1,x2+1):
  print (i)

#questão 3

n=int(input("digite um numero:"))
for i in range(1,10+1):
  print(f"{i} x {n} = {i*n}")

#questão 4

impar = 0
par = 0 

for i in range(10):

  n = int(input("A) Digite um numero inteiro:"))
  if n%2 ==0:
      par+=1
  else:
    impar+1

    print("A) a quantidade de numeros impares é:")