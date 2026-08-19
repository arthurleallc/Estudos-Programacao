print("Calculando compra")

p=float(input("Digite o valor da compra: R$"))
f=input("Forma de pagamento: ")
if f=="à vista":
    t=p-(p*5/100)
    print(f"Total: R${t:.2f}")
elif f=="cartão":
    t=p+(p*15/100)
    print(f"Total: R${t:.2f}")
else:
    print("Forma de pagamento inválida")
