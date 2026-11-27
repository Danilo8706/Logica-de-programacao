
def fac():
    numero = int(input("digite o numero"))
    numero2 = numero
    for contador in range(numero):
        resultado = numero * contador
        numero2 -= 1
    print(resultado)



fac()