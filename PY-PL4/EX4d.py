#Determinar, de uma sequência de valores lidos, o número de valores que são maiores que os seus dois 
#vizinhos. Note que se devem excluir as extremidades. 
#Exemplo: {8,2,4,1,6,12,5,9} São dois. 
n=int(input("Quantos números você quer inserir? "))
lista = []
cont = 0

for i in range(n):
    num=int(input("Digite um número: "))
    lista.append(num)
if n > 1:        
    for i in range(1, n-1):
        if lista[i] > lista[i-1] and lista[i] > lista[i+1]:
            print("O número", lista[i], "é maior que seus vizinhos")
            cont += 1
print("Número de valores maiores que os seus dois vizinhos, na sequência",lista,"é:",cont)