#Exercício 1 de listas


# frutas=[]
# n=0
# print("digite 5 frutas:")
# for i in range(5):
    
#     frutas.append(input(""))
#     frutas.sort()
# print(frutas)


# Exercício 2

#numeros=[10,20,30,40,50]
#numeros.sort(reverse=True)
#print(numeros)


#Exercício 3

#alunos=["lukas", "lukete", "vitor"]

# alunos.append("bia")
# alunos.append("joao")
# print(alunos)

#Exercício 4


# linguagens=["Python","Java","C++","PHP"]
# linguagens.insert(1,"JavaScript")
# print(linguagens)

#Exercício 5

# lista=[1,2,3,4,5,6]
# print(lista)
# lista.pop()
# print(lista)

#Exerecício 6

# cores=["azul","verde","vermelho","verde","amarelo"]
# cores.remove("verde")
# print(cores)

#Exercício 7

# animais=["tatu","tamandua","capivara","onça","tucano"]
# del animais[2]
# print(animais)

#Exercício 8

sorteio=[]
while True:
    add=input("voce quer adicional algum nome a lista? ")
    if add =="s":
        sorteio.append(input("qual nome voce deseja escolher?"))
    else:
        break