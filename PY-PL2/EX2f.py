saldo_medio=float(input("Digite o saldo médio da conta: "))
pc20=0.2 * saldo_medio
pc30=0.3 * saldo_medio
pc40=0.4 * saldo_medio
if saldo_medio < 200:
    print("Nenhum crédito concedido.")
elif saldo_medio >= 200 and saldo_medio <= 400:
    print("Crédito concedido até", pc20, "€.")
elif saldo_medio > 400 and saldo_medio <= 600:
    print("Crédito concedido até", pc30, "€.")
elif saldo_medio > 600:
    print("Crédito concedido até", pc40, "€.")