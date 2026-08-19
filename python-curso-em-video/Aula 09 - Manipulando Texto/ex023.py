#Separando dígitos de um número

n=int(input("Informe um número: "))
print(f"Analisando o número {n}")
print(
    f"Unidade: {(n//1%10)}",
    f"Dezena: {(n//10%10)}",
    f"Centena: {(n//100%10)}",
    f"Milhar: {(n//1000%10)}",
    sep="\n")
