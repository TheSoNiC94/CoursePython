impares = 0
maior_par = None

while impares < 5:
    try:
        num = int(input("Introduza um número inteiro: "))
    except ValueError:
        print("Por favor, introduza um número inteiro válido.")
        continue

    if num % 2 != 0:
        impares += 1
    else:
        if (maior_par is None) or (num > maior_par):
            maior_par = num

if maior_par is not None:
    print(f"O maior número par introduzido foi: {maior_par}")
else:
    print("Não foi introduzido nenhum número par.")