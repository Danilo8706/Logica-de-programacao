#4.	Desenvolver uma estrutura modular com uma função que recebe através de parâmetro um número inteiro
#  que corresponde a um mês do ano e retorna com o nome desse mês. Por exemplo, se o mês enviado for
#  1 a função deverá retorna janeiro, se o mês enviado for 2 a função deverá retornar fevereiro e
#  assim por diante.
def mes():
    if escolha == 1 :
        print ("janeiro")
    elif escolha ==2 :
        print("fevereiro")
    elif escolha ==3 :
        print("março")
    elif escolha ==4 :
        print("abril")
    elif escolha ==5 :
        print("maio")
    elif escolha ==6 :
        print("junho")
    elif escolha ==7 :
        print("julho")
    elif escolha ==8 :
        print("agosto")
    elif escolha ==9 :
        print("setembro")
    elif escolha ==10 :
        print("outubro")
    elif escolha ==11 :
        print("novembro")
    elif escolha ==12 :
        print("dezembro")


escolha = int(input("digite o mês"))
mes()



