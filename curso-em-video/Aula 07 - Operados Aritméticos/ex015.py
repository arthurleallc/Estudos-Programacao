# Aluguel de carros

dias = int(input("Quantos dias alugados? "))
quilometros = float(input("Quantos Km rodados? "))

total = (dias * 60) + (quilometros * 0.15)

print(f"O total a pagar é de R${total:.2f}")
