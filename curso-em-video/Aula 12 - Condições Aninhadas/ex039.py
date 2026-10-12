# Alistamento Militar

from datetime import date
nasc = int(input("Digite seu ano de nascimento: "))

idade = date.today().year - nasc

print(f"Quem nasceu em {nasc} tem {idade} anos em {date.today().year}.")

if idade < 18:
    print(f"Ainda vai se alistar no exército, faltam {18 - idade} anos.\n"
          f"Seu alistamento será em {18 + nasc}.")
elif idade == 18:
    print("Já é a hora de se alistar.\n"
          "Seu alistamento será esse ano.")
else:
    print(f"Você já deveria ter se alistado a {idade - 18} anos.\n"
          f"Seu alistamento foi em {nasc + 18}.")
