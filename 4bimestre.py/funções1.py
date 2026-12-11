#Exercício 1

def area_circulo(raio):
    return 3.14 * raio ** 2

def area_triangulo(base1,altura1):
    return base1 * altura1 / 2


def area_retangulo(base, altura):
    return base * altura


print("calculo das areas de figuras planas")
print("1.círculo")
print("2.triângulo")
print('3.retângulo')

figura =input("qual figura deseja calcular? ")

if figura == "1":
    raio = float(input("digite o valor do raio: "))
    print("a area do circulo é: ", area_circulo(raio))
    
if figura == "2":
    base1 = float(input("digite o valor da base: "))
    altura1 = float(input("digite o valor da altura: "))
    print(f"a area do triangulo é: {area_triangulo(base1, altura1)}")

if figura == "3":
    base = float(input("digite o valor da base: "))
    altura = float(input("digite o valor da altura: "))
    print("a area do retangulo é: ", area_retangulo(base, altura))