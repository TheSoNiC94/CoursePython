numeros = 0
soma = 0

print("Digite números inteiros. A sequência deve ter pelo menos 5 números e a soma deve ser superior a 100.")

while numeros < 5 or soma <= 100:
    num = int(input("Digite um número: "))
    numeros += 1
    soma += num

print("Sequência digitada:", numeros)
print("Soma dos elementos:", soma)