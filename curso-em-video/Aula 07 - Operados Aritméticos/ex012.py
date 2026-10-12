# Calculando desconto

preco = float(input("Qual é o preço do produto? R$"))

precofinal = preco - (preco * 0.05)

print(f"O produto que custava R${preco:.2f} tem 5% de desconto, caindo o preço para R${precofinal:.2f}")
