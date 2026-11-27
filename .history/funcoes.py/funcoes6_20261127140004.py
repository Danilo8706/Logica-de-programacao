#6.	Baseie-se na série de Fibonacci formada
#  pela sequência: 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, etc. 
# Desenvolver uma estrutura modular com uma função que
#  recebe através de parâmetro um número indicando a 
# posição do termo e retorna o valor correspondente
#  na sequência de Fibonacci.
def fibo():
    escolha = int(input("digite a posição"))
    a = 1
    b= 0 
    c =  a + b
    
    for contador in range(escolha):
        a = 1
            b= 0 
            c =  a + b
        resposta = c + a
        b = a
        
        
    print (resposta)

fibo()


    