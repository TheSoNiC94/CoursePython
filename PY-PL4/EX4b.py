# Ler uma lista de N números e escrevê-los pela ordem inversa.

N = int(input("Quantos números deseja inserir? "))
lista = []

for i in range(N):
    num = int(input("Digite um número: "))
    lista.append(num)

print("Lista na ordem inversa:")
for num in reversed(lista):
    print(num)