#Conversor de moedas
print("Considere:\n(Dólar américano - USD) US$ 1 = R$ 5,07\n(Euro - EUR) € 1 = R$ 5,86\n(Libra esterlina - GBP) £ 1 = R$ 6,77")

r=float(input("Quantos dinheiro você tem? R$"))
print(f"Com R${r:.2f} você pode comprar US${r/5.07:.2f}, €{r/5.86:.2f} e £{r/6.77:.2f}")

#d=float(input("Quantos dólares você tem? "))
#print(f"${d:.2f} vale R${d*5.07:.2f}")
