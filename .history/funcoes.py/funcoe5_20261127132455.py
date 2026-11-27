
def fac():
    numero = int(input("digite o numero"))
    numero2 = numero
    for contador in range(numero):
        resultado = numero * numero2
        numero2 -= 1
    print("resultado")



fac()