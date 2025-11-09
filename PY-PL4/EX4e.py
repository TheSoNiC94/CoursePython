#Dado uma lista de N elementos determine a maior diferença entre dois elementos consecutivos.
n=int(input("Quantos números você quer inserir? "))
lista = []

for i in range(n):
    num=int(input("Digite um número: "))
    lista.append(num)
if n != 0:
    maior_diferenca = (lista[1] - lista[0])
    for i in range(1, n-1):
        diferenca = (lista[i+1] - lista[i])
        if diferenca > maior_diferenca:
            maior_diferenca = diferenca
    print("A maior diferença entre dois elementos consecutivos na sequência", lista, "é:", maior_diferenca)