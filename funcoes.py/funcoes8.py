#8.	Desenvolver uma estrutura modular com uma função que calcula e retorna o peso ideal, utilizando as seguintes fórmulas:
#●	Para homens: (72.7 * Alt) - 58;
#●	Para mulheres: (62.1 * Alt) - 44.7.
#Obs. No corpo do programa principal deve-se obter os dados de entrada: sexo e altura (em metros

def ideal():
    sexo = int(input("digite seu sexo "))
    alt = float(input("digite sua altura"))
    if sexo == 1:
        peso = (72.7 * alt) - 58
        print(peso)
    if sexo == 2:
        (62.1 * alt) - 44.7
        print(f"{peso}")

ideal()