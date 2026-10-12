# Conversor de moedas

print(
    "Considere:",
    "(Dólar americano - USD) US$ 1 = R$ 5,07",
    "(Euro - EUR) € 1 = R$ 5,86",
    "(Libra esterlina - GBP) £ 1 = R$ 6,77",
    sep="\n"
)

reais = float(input("Quanto dinheiro você tem? R$"))

print(
    f"Com R${reais:.2f} você pode comprar "
    f"US${reais / 5.07:.2f}, "
    f"€{reais / 5.86:.2f} e "
    f"£{reais / 6.77:.2f}"
)