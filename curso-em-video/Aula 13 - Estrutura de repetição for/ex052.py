# Números primos

numero = int(input("Digite um número: "))
total = 0

for contador in range (1, numero + 1):
    if numero % contador == 0:
        print("\033[34m", end="")
        total = total + 1
    else:
        print("\033[31m", end="")
    print(f"{contador}", end=" ")

print(f"\n\033[mO valor {numero} foi divisível {total} vezes.")
if total == 2:
    print("É um número primo.")
else:
    print("Não é um número primo.")
