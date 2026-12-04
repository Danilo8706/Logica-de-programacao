#7.	Desenvolver uma estrutura modular com uma função que calcula e retorna o Gasto Energético Basal (GEB)
# , utilizando as seguintes fórmulas:
#	Para os homens: GEB = 66.47 + (13.75 * PC) + (5 * Alt) – (6.76 * I);
#	Para as mulheres: GEB = 655.1 + (9.56 * PC) + (1.85 * Alt) – (4.67 * I);
#Onde: PC- Peso Corporal em “kg”; Alt- altura em “cm” e I- Idade. Obs. No corpo do programa principal
#  deve-se obter os dados de entrada: sexo, peso corporal, altura e idade e a função deverá receber estes
#  dados através de parâmetros retornando o gasto energético basal calculado.
peso= 0
altura = 0
idade = 0
def GEB():
    sexo= input("escolha o sexo\n1= masculino 2 = feminino")
    peso = int(input("digite seu peso"))
    altura = int(input("digite altura"))
    idade = int(input("digite idade"))
    
    gasto2 = int(655.1 + (9.56 * peso) + (1.85 * altura) - (4.67 * idade))
    gasto1 = int(66.47 + (13.75 * peso) + (5 * altura) - (6.76 * idade))
    
    if sexo == "2":    
        print (gasto2)
    if sexo == "1":
        print (gasto1)
        
GEB()
