#Aumentos múltiplos

s=float(input("Qual é o salário do funcionário? R$"))
if s<=1250:
    print(f"Quem ganhava R${s:.2f} passa a ganhar R${s+(s*15/100):.2f} agora.")
else:
    print(f"Quem ganhava R${s:.2f} passa a ganhar R${s+(s*10/100):.2f} agora.")
