
def fac(valor):
    numero2 = valor
    for contador in range (valor):
        numero = valor * numero2
        numero2 = numero2 -1
    resultado = numero
    print ("resultado")


valor = int(input("digite o numero"))

fac(valor)