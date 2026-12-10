# Estatísticas em produtos

total = prod1000 = menor = 0
barato = ""

print("LOJA")

while True:
    produto = input("Produto: ")
    preco = int(input("Preço: R$"))

    sn = input("Quer continuar? (S/N) ").upper()

    while sn not in "SN":
        sn = input("Resposta inválida! Quer continuar? (S/N) ").strip().upper()[0]

    total += preco

    if preco > 1000:
        prod1000 += 1

    if menor == 0 or preco < menor:
        menor = preco
        barato = produto

    if sn == "N":
        break

print(f"O total da compra foi: {total:.2f}",
      f"Temos {prod1000} produtos custando mais de R$1000.00",
      f"O produto mais barato foi {barato} que custa R${menor:.2f}",
      sep = "\n"
      )
