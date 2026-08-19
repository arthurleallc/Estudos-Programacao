#Calculando desconto

p=float(input("Qual é o preço do produto? R$"))
print(f"O produto que custava R${p:.2f} tem 5% de desconto, caindo o preço para R${p-(p*5/100):.2f}")
