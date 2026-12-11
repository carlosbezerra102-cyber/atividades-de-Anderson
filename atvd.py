#exercício do quadro

a=int(input("digite um numero aleatorio:"))

b=int(input("digite outro numero(que seja maior que o segundo):"))

soma=0

if(a<b):
    for i in range(a,b+1):
        soma+=i
    print(f"a soma desses intervalos é: {soma}")


else:
    print("o primeiro numero é maior ou igual ao segundo, portanto esta errado")

#questao 2

n1=int(input("1º) digite o primeiro termo:"))
n2=int(input("2º) digite a quantidade de termos:"))
n3=int(input("3º) qual a razao entre os termos:"))

soma=0

for i in range(n1,n2,n3):
        n1+=n3
print(f"A) seu valor é({n1})")

