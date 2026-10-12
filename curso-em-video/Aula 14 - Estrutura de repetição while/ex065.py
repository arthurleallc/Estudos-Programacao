# Maior e Menor valores

n = int(input("Digite um número: "))

cont = 1
soma = maior = menor = n

resp = input("Quer continuar? (S/N) ").upper()

while resp != "S" and resp != "N":
    resp = input("Digite apenas S ou N! Quer continuar? (S/N) ").upper()

while resp == "S":
    n = int(input("Digite um número: "))

    cont += 1
    soma += n

    if n < menor:
        menor = n

    if n > maior:
        maior = n

    resp = input("Quer continuar? (S/N) ").upper()

    while resp != "S" and resp != "N":
        resp = input("Digite apenas S ou N! Quer continuar? (S/N) ").upper()

media = soma / cont

print(f"Você digitou {cont} números e a média foi {media:.2f}\n"
      f"O menor valor foi {menor} e o maior foi {maior}")
