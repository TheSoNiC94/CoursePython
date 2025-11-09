num=float(input("Introduza o primeiro número: "))
soma=0
count=0
while num != 0:
    soma += num
    count += 1
    num = float(input("Introduza o próximo número (0 para terminar): ")) 
print("A média dos números é", soma / count)
