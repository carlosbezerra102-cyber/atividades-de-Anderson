#Exercício 3
a=0
b=4

palavras=[]

print("Digite algumas palavras da sua escolha")
print("quando desejar sair, pressione sair")

while True:
    lista=input("digite as palavras escolhidas:"). strip()
    if lista.lower()== "sair":
        break
    palavras.append(lista)
    if b>a:
        maior_palavra=max(palavras, key=len)

print(f"a maior palavra é: {maior_palavra} com {len(maior_palavra)} caracteres")

if not palavras:
 print("Nenhuma palavra foi digitada")
else:
   print ("essas  palavras tem a mesma quantidade de caracteres ")