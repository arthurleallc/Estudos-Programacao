# Grupo da Maioridade

from datetime import date
totalmaior = 0
totalmenor = 0

for pessoas in range (1, 8):
    nasc = int(input(f"Digite o ano de nascimento da {pessoas}° pessoa: "))
    idade = date.today().year - nasc
    if idade >= 18:
        totalmaior = totalmaior + 1
    else:
        totalmenor = totalmenor + 1

print(f"Temos {totalmaior} pessoas maiores de idade.\n"
      f"Temos {totalmenor} pessoas menores de idade.")
