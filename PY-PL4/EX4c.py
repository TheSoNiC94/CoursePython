# Dada uma lista de N números inteiros, determinar o maior e
# o menor elemento assim como as respetivas posições.

N = int(input("Quantos números deseja inserir? "))
numeros = []

for i in range(N):
    num = int(input("Digite um número: "))
    numeros.append(num)

maior = max(numeros)
menor = min(numeros)

posicoes_maior = [i+1 for i, x in enumerate(numeros) if x == maior]
posicoes_menor = [i+1 for i, x in enumerate(numeros) if x == menor]

print("Maior elemento:" ,maior, "posições:" ,posicoes_maior)
print("Menor elemento:" ,menor, "posições:" ,posicoes_menor) 