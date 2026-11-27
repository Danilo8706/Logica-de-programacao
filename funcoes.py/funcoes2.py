#2.	Desenvolver uma estrutura modular com uma função que recebe através de parâmetro
#  um número inteiro e retorna um valor booleano indicando se o número é par ou não.
def par():
    if numero % 2 ==0:
        print("esse valor é par")

    else:
        print("esse valor é impar")


numero = int(input("digite o numero"))

par()