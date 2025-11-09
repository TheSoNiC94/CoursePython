#a. Ler uma lista de N números inteiros e escrevê-lo pala
#  mesma ordem.
lista=[]
nnumeros=int(input("Quantos números quer introduzir? "))
for i in range(nnumeros):
    num = int(input("Introduza o número: "))
    lista.append(num)

for item in lista:
    print(item)
