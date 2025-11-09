N = int(input("Quantos alunos tem a turma? "))
idade_limite = int(input("Introduza a idade minima: "))

contador = 0

for i in range(N):
    idade = int(input(f"Idade do aluno {i+1}: "))
    if idade > idade_limite:
        contador += 1

percentagem = (contador / N) * 100 if N > 0 else 0

print(f"Percentagem de alunos com idade superior a {idade_limite}: {percentagem:.2f}%")