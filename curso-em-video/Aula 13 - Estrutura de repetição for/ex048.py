# Soma ímpares múltiplos de três

soma = 0
contador = 0
for numero in range(1, 501, 2):
    if numero % 3 == 0:
        contador = contador + 1
        soma = soma + numero
print(f"A soma de todos os {contador} valores solicitados é {soma}.")
