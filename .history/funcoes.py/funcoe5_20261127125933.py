def fac(resultado):
    numero2 = numero
    for contador in range (numero):
        numero = numero * numero2
        numero2 = numero2 -1
    resultado = numero


numero = int(input("digite o numero"))

fac(resultado)