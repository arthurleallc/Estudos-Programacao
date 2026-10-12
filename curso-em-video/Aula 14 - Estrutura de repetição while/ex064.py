# Tratando vários valores v1.0

cont = soma = n = 0

while n != 999:
    n = int(input("Digite um número (999 para parar): "))
    if n != 999:
        cont += 1
        soma += n

print(f"Você digitou {cont} números e a soma deles é {soma}.")
