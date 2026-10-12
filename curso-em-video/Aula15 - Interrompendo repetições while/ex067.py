# Tabuada v3.0

while True:
    num = int(input("Digite um número para ver sua tabuada: "))
    if num < 0:
        break
    for t in range (1, 11):
        print(f"{num} x {t} = {num * t}")

print("Programa encerrado.")
