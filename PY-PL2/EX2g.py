carg=int(input("Indique o cargo do funcionário (101-Gerente, 102-Engenheiro, 103-Técnico): "))
salar=float(input("Indique o salário do funcionário: "))
if carg == 101:
    print("O salário antigo do gerente era", salar, "€. O salário novo é", salar * 1.25, "€. E a diferença é", salar * 0.25, "€.")
elif carg == 102:
    print("O salário antigo do engenheiro era", salar, "€. O salário novo é", salar * 1.20, "€. E a diferença é", salar * 0.20, "€.") 
elif carg == 103:
    print("O salário antigo do técnico era", salar, "€. O salário novo é", salar * 1.15, "€. E a diferença é", salar * 0.15, "€.")
else:
    print("O salário antigo do funcionário era", salar, "€. O salário novo é", salar * 1.10, "€. E a diferença é", salar * 0.10, "€.")