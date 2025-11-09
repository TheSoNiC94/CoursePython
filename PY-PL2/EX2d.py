Estado_civil = input("Digite o seu estado civil (solteiro = 0 ou casado = 1): ").strip().lower()
Idade = int(input("Digite a sua idade: "))
match Estado_civil:
    case "0":
        if Idade < 25:
            print("Grupo 1")
        elif Idade >=25:
            print("Grupo 2")
    case "1":
        if Idade < 34:
            print("Grupo 3")
        elif Idade >=34:
            print("Grupo 4")