nalunos=int(input("Quantos alunos? "))
count=0
for i in range(nalunos):
    nota=float(input("Introduza a nota do aluno: "))
    if nota <= 9.5:
        count += 1
print("A quantidade de alunos com nota negativa é", count)