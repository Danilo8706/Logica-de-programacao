#1.	Desenvolver uma estrutura modular com um procedimento que recebe através de parâmetro
#  um número inteiro e apresenta a tabuada deste número.
def tabuada() :
    for contador in range(11):
        print(valor*contador)


valor = int(input("digite um valor"))

tabuada()