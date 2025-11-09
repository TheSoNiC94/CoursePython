#Dado uma lista de N elementos indicar quantos são múltiplos de 3.
n=int(input("Quantos números você quer inserir? "))
lista = []
cont = 0

for i in range(n):
    num=int(input("Digite um número: "))
    lista.append(num)
    if lista[i] % 3 == 0:
        cont += 1
print("Na sequência indicada existem", cont, "números múltiplos de 3.")