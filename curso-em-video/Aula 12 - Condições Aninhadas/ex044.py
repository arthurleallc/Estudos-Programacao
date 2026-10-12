# Gerenciador de Pagamentos

preco = float(input("Digite o valor do produto: R$"))

forma = int(input(
    "FORMAS DE PAGAMENTO.\n"
    "1 - à vista / pix\n"
    "2 - à vista no cartão\n"
    "3 - 2x no cartão\n"
    "4 - 3x ou mais no cartão\n"
    "Qual a forma de pagamento? "
))

if forma == 1:
    total = preco - (preco * 0.10)

elif forma == 2:
    total = preco - (preco * 0.05)

elif forma == 3:
    total = preco
    parcela = total / 2
    print(f"Sua compra será parcelada em 2x de R${parcela:.2f} sem juros.")

elif forma == 4:
    quantidadeparcelas = int(input("Quantas parcelas? "))

    if quantidadeparcelas < 3:
        print("O número mínimo de parcelas é 3.")
        total = preco
    else:
        total = preco * 1.20
        parcela = total / quantidadeparcelas
        print(
            f"Sua compra será parcelada em {quantidadeparcelas}x "
            f"de R${parcela:.2f} com juros."
        )

else:
    total = preco
    print("Opção inválida de pagamento. Tente novamente.")

print(f"Sua compra de R${preco:.2f} vai custar R${total:.2f} no final.")
