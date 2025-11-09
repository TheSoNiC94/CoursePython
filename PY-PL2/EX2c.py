preço_hora=7.50
preço_hora_extra=10
horas_trabalhadas=int(input("Digite o número de horas trabalhadas: "))
if horas_trabalhadas <= 36:
    salário=horas_trabalhadas * preço_hora
else:
    horas_extras=horas_trabalhadas - 36
    salário=36 * preço_hora + horas_extras * preço_hora_extra
print("O salário a receber é:", salário, "€.")
# This code calculates the salary based on hours worked, applying a different rate for overtime (hours