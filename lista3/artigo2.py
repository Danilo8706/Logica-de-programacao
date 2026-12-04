#2 - Determinada empresa vende 10 artigos diferentes. Para cada artigo,
#  a empresa o identifica com um código numérico e o preço de venda.
#  Faça um algoritmo para ler os 10 artigos e exibir o código e o preço
#  dos 3 artigos mais caros da empresa.

artigos = []

# 1. Lê os 10 artigos
for i in range(10):
    codigo = int(input("Digite o código do artigo: "))
    preco = float(input("Digite o preço do artigo: "))
    # Guarda o preço primeiro para o sort() ordenar pelo valor
    artigos.append([preco, codigo])

# 2. Ordena do maior preço para o menor
artigos.sort(reverse=True)

# 3. Mostra os 3 primeiros (os mais caros)
print("\nOs 3 artigos mais caros são:")
for i in range(3):
    print(f"Código: {artigos[i][1]} - Preço: R$ {artigos[i][0]:.2f}")
