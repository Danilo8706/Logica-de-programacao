numero2 = 0
def fac():
    numero2 = numero
    for contador in range (numero):
        numero = numero * numero2
        numero2 = numero2 -1
    print (numero)


numero = int(input("digite o numero"))
fac()