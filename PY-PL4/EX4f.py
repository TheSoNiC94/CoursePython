#Ler uma lista de N elementos e calcular a média dos 
# elementos ímpares
n = int(input("Quantos números você quer inserir? "))
lista = []
soma = 0
cont = 0
for i in range(n):
    num = int(input("Digite um número: "))
    lista.append(num)
if lista[i] %2 ==1:
        soma += num
        cont += 1
print("A media dos números ímpares na sequência", lista, "é:", soma / cont )