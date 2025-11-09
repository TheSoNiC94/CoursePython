x=int(input("Introduza o valor inicial do intervalo: "))
y=int(input("Introduza o valor final do intervalo: "))

if x > y:
    x, y = y, x

for i in range(x, y + 1):
    if i %2 == 0:
        print(i, end=" ")