# Classificando Atletas

from datetime import date
atual = int(input("Digite seu ano de nascimento: "))

idade = date.today().year - atual

if idade <= 9:
    categ = "Mirim"
elif idade <= 14:
    categ = "Infantil"
elif idade <= 19:
    categ = "Júnior"
elif idade <= 25:
    categ = "Sênior"
else:
    categ = "Master"

print(f"O atleta tem {idade} anos.\n"
      f"Categoria: {categ}")
