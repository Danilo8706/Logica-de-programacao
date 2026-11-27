#6.	Baseie-se na série de Fibonacci formada
#  pela sequência: 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, etc. 
# Desenvolver uma estrutura modular com uma função que
#  recebe através de parâmetro um número indicando a 
# posição do termo e retorna o valor correspondente
#  na sequência de Fibonacci.
def fibo():
    escolha = int(input("digite a posição"))
    a = 0
    b= 1 
    #c =  a + b
    
    for contador in range(escolha- 1):
        
        resposta = a + b
        a = b
        b = resposta
                
        print (resposta)

fibo()


    