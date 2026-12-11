qtd_notas=int(input("Insira a quantidade de notas: " ))

soma=0

for i in range (qtd_notas):
    notas= int(input("A) coloque as notas de cada aluno: "))
    soma+=qtd_notas
    if i==0:

     maior_nota=notas
     menor_nota=notas

    if notas>=maior_nota:
       maior_nota=notas
    if notas>=menor_nota:
       menor_nota=notas

    media=soma+notas/qtd_notas
    print(f"A media de notas é {media}")

    



















#==========lanchonete===========
#adicionar pedido
# consutar total da conta
# calcular desconto 
# finalizar pedido