# Separando dígitos de um número

numero = int(input("Informe um número: "))

print(f"Analisando o número {numero}")

unidade = numero % 10
numero = numero // 10

dezena = numero % 10
numero = numero // 10

centena = numero % 10
numero = numero // 10

milhar = numero % 10

print(
    f"Unidade: {unidade}",
    f"Dezena: {dezena}",
    f"Centena: {centena}",
    f"Milhar: {milhar}",
    sep="\n"
)
