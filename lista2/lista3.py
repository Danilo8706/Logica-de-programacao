#3- Faça um programa que leia e monte dois vetores de números inteiros com 20 números cada.
#  Depois de montados, gere um terceiro vetor formado pela diferença dos dois vetores lidos,
#  um quarto vetor formado pela soma dos dois vetores lidos e por último um quinto vetor formado
#  pela multiplicação dos dois vetores lidos.
import random

vetor1=[]#vetor1
vetor2=[]#vetor2
vetor3=[]#vetor da diferença dos dois
vetor4=[]#soma do vetor 1 e 2
vetor5=[]#multiplicação do vetor 1 e 2
for contador in range (20):
    vetor1.append(random.randint(1,100))
    vetor2.append(random.randint(1,100))
    vetor3.append( vetor1[contador] - vetor2[contador])
    vetor4.append(vetor1[contador] + vetor2[contador])
    vetor5.append(vetor1[contador] * vetor2[contador])
print("primeiro numero")
print(vetor1)
print("segundo numero")
print(vetor2)
print("diferença do numero 2 para o 1")
print(vetor3)
print("soma dos dois numeros")
print(vetor4)
print("multiplicação dos dois numeros")
print(vetor5)