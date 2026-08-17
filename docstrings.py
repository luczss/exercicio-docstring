#EXERCICIOS DOCSSTRINGS
"""
#1
def somar_numeros(a: float, b: float) -> float:
    #A função realiza a soma de dois números.
    return a + b


x = float(input('Primeiro número: '))
y = float(input('Segundo número: '))
soma = somar_numeros(x, y)
print(f'O resultado da soma é {soma}')
"""
"""
#exercicio 2
#exercicio 3 soma dos quadrados
def quadrado(numero: float) -> float:
    #Retorna o quadrado de um número.
    return numero ** 2
def soma_quadrados(x: float, y: float) -> float:
    #retorna a soma dos quadrados de dois numeros
    return quadrado(x) + quadrado(y)

x = float(input('Informe um numero: '))
resultado: float = quadrado(x)
print(f'O numero elevado ao quadrado é {resultado}')

x=int(input('Primeiro numero: '))
y=int(input('Segundo numero: '))
resultados = soma_quadrados(x, y)
print(f' a soma dos quadros é {resultados}')
"""
"""
#exercicio4

def calcular_media(python:float=0, calculo:float=0, webdev:float=0):
    media = (python + calculo + webdev) / 3
    print(f'media: {media}')
    #recebe tres notas e divide por 3

calcular_media(9,9,9)
"""
"""
#exercicio 5
def calcular_salario(salario: float) -> float:
    #Calcula e retorna o salário de um funcionário.
    if salario > 2000:
        return salario + salario * 7 / 100
    else:
        return salario + salario * 15 / 100

salario = float(input('Informe o seu salario: '))
print(f'Salario atualizado: {calcular_salario(salario)}')
"""
"""
#exercicio 6

def soma_divisores(numero: int) -> int:
    #Calcula o somatório dos divisores de um número inteiro
    soma = 0
    for i in range(1, numero+1):
        if numero % i == 0:
            soma += i
    return soma

def soma_divisores_com_lista(numero: int) -> int:
    #Calcula o somatório dos divisores de um número inteiro.
    lista = []
    for i in range(1, numero+1):
        if numero % i == 0:
            lista.append(i)
    return sum(lista)

n = int(input('Digite um numero inteiro: '))
print(f'Somatorio dos divisores: {soma_divisores(n)}')
print(f'Somatorio dos divisores: {soma_divisores_com_lista(n)}')
"""