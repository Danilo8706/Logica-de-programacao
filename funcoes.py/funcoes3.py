#3.	Desenvolver uma estrutura modular com uma função que recebe através
#  de parâmetro dois números inteiros e retorna um valor booleano indicando
#  se o primeiro número é múltiplo do segundo.


##se o primeiro resultado é um resultado possivel de multiplicação do segundo == certo
##caso o contrário== errado

def multiplo():
    if valor1 % valor2 == 0:
        print ("numero 1 é multiplo de numero 2")
    else:
        print("numero 1 não é multiplo de numero 2")
valor1 = int(input("digite o primeiro numero: "))
valor2 = int(input("digite o segundo numero: "))

multiplo()