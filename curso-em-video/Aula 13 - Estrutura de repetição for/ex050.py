# Soma dos pares

soma = 0
cont = 0
for contador in range (1, 7):
    numero = int(input(f"Digite o {contador}° valor: "))
    if numero % 2 == 0:
        cont = cont + 1
        soma = soma + numero
print(f"Você informou {cont} números pares e a soma é {soma}")
