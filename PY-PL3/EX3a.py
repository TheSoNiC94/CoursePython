nalunos=int(input("Quantos alunos? "))
soma=0
for i in range(nalunos):
    nota=float(input("Introduza a nota do aluno: "))
    soma= soma + nota
print("A média das notas da turma é", soma / nalunos)