num1=float(input("Digite o valor a pagar: "))
num2=float(input("Digite o valor dado para fazer o pagamento: "))
troco=num2-num1
gorgeta=troco*0.10  # 10% de gorgeta sobre o troco
troco_efetivo=troco-gorgeta

print("O troco final a devolver após gorgeta é:", troco_efetivo,"€", "e a gorgeta é:", gorgeta, "€.")
# This code calculates the change to be returned after a payment and the tip, assuming a 10% tip on the change amount. It prints both the effective change and the tip amount.