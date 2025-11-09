#Ler uma lista de N elementos e ordene-os crescentemente
n = int(input("Quantos números você quer inserir? "))
lista = []

for i in range(n):
    num=float(input("Digite um número: "))
    lista.append(num)

lista.sort()
print("A lista ordenada é:", lista)