#Em uma classe há n alunos, cada um dos quais realizou k provas com pesos distintos.
#Dados n , k, os pesos das k provas e as notas de cada aluno, calcular a média 
#ponderada das provas para cada aluno e a média aritmética da classe em cada uma das provas
notas= []
peso = []
mediaturma= []
provas = 0
nota= 0
notass = 0
n = int(input("quantos alunos tem?")) #quantos alunos
provas = int(input("quantas provas o aluno precisa fazer?"))
for contadors in range(provas):
    peso.append(int(input(f"digite o peso da prova {contadors+1}")))#peso


for posição in range(n):#pede cada aluno
    for contador in range(provas):#pega a nota separadamente
            nota = int(input(f"digite a nota {contador+1}"))
            nota= nota * peso[contador]
            notass += nota / sum(peso)
    notas.append(notass)
    media=0
    notass= 0
mediaturma = sum(notas)/n
print("a média de cada aluno")
print(f"{notas}")
print ("a média da turma")
print (f"{mediaturma}")