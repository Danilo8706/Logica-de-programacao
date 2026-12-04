#Desenvolva uma estrutura modular com uma função que recebe através de parâmetro uma cadeia de caracteres e
#retorna verdadeiro se “todos” os caracteres alfabéticos da cadeia são minúsculos e falso caso contrário.
lista= []
def minus(texto):
    return texto.islower()



frase = input("digite um texto em minusculo")

print(minus(frase))