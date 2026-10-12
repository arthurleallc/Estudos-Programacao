# Aumentos múltiplos

salario = float(input("Qual é o salário do funcionário? R$"))

sal15 = salario + (salario * 0.15)
sal20 = salario + (salario * 0.10)

if salario <= 1250:
    print(
        f"Quem ganhava R${salario:.2f} passa a ganhar "
        f"R${sal15:.2f} agora."
    )
else:
    print(
        f"Quem ganhava R${salario:.2f} passa a ganhar "
        f"R${sal20:.2f} agora."
    )
