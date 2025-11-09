#a.
num1=int(input("Digite o primeiro numero inteiro: "))
num2=int(input("Digite o segundo numero inteiro: "))
produto=num1*num2

print("O produto de", num1, "e", num2, "é:", produto, ".")
# This code calculates the product of two integers and prints the result.

#b.
num1=int(input("Digite o primeiro numero inteiro: "))
num2=int(input("Digite o segundo numero inteiro: "))
num3=int(input("Digite o terceiro numero inteiro: "))
soma=num1+num2+num3
média=soma/len([num1, num2, num3])

print("A média de", num1, ",", num2, "e", num3, "é:", média, ".")
# This code calculates the average of three integers and prints the result.

#c.
num1=int(input("Digite o primeiro numero inteiro: "))
num2=int(input("Digite o segundo numero inteiro: "))
divisão_inteira=num1//num2

print("A divisão inteira de", num1, "por", num2, "é:", divisão_inteira, ".")
# This code calculates the integer division of one integer by another and prints the result.

#d.
num1=int(input("Digite o numero inteiro: "))
antecessor=num1-1
sucessor=num1+1

print("O antecessor de", num1, "é:", antecessor, "e o sucessor é:", sucessor, ".")
# This code calculates the predecessor and successor of an integer and prints the results.

#e.
base=float(input("Digite a base do triângulo: "))
altura=float(input("Digite a altura do triângulo: "))
área=base*altura/2

print("A área de um triângulo com base", base, "e altura", altura, "é:", área, ".")
# This code calculates the area of a triangle given its base and height and prints the result.

#f.
preço_do_produto=float(input("Digite o preço do produto: "))
taxa_de_iva= 0.23  # 23% de IVA
preço_com_iva=preço_do_produto * (1 + taxa_de_iva)

print("O preço do produto com IVA é:", preço_com_iva, ".")
# This code calculates the price of a product including VAT (IVA) and prints the result.

#g.
num1=float(input("Digite o valor a pagar: "))
num2=float(input("Digite o valor dado para fazer o pagamento: "))
troco=num2-num1
gorgeta=troco*0.10  # 10% de gorgeta sobre o troco
troco_efetivo=troco-gorgeta

print("O troco final a devolver após gorgeta é:", troco_efetivo,"€", "e a gorgeta é:", gorgeta, "€.")
# This code calculates the change to be returned after a payment and the tip, assuming a 10% tip on the change amount. It prints both the effective change and the tip amount.

#h.
num1=int(input("Digite um número inteiro com 3 algarismos: "))
print("O número introduzido com os digitos separados por espaços é:", num1 // 100, num1 // 10 % 10, num1 % 10, ".")
# This code takes a three-digit integer input and prints each digit separated by spaces.