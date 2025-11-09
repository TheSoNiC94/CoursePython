#Dados conjuntos de elementos list1 e list2 de n1 elementos e n2 
# elementos, respetivamente, escrever no ecrã os elementos comuns
#  das duas listas. 
# Considere uma 1ª versão que pode contemplar repetidos; 
# Numa 2ª versão não apresente repetidos; 
n1 = int(input("Quantos números você quer inserir na lista 1? "))
list1 = []
list2 = []
contador= 0
listafinal = []

for i in range(n1):
    num=float(input("Digite um número: "))
    list1.append(num)

n2 = int(input("Quantos números você quer inserir na lista 2? "))

for i in range(n2):
        num=float(input("Digite um número: "))
        list2.append(num)

for elem1 in list1:
    for elem2 in list2:
        if elem1 == elem2:
            if elem1 not in listafinal:
                listafinal.append(elem1)
            print("O número", elem1, "é comum às duas listas.")

