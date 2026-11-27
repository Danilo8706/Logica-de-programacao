
def fac():
    tudo = 0
    numero = int(input("digite o numero"))
    
    for contador in range(numero):
        resultado = numero * (numero-(contador+1))
        tudo += resultado
        
        
    print(tudo)



fac()