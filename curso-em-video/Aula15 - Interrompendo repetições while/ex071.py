# Simulador de Caixa Eletrônico

valor = int(input('Que valor você quer sacar? R$'))
total = valor
ced = 50
totced = 0

while True:
    if total >= ced:
        total -= ced
        totced += 1
    else:
        if totced > 0:
            print(f'Total de {totced} cédulas de R${ced}')

        if ced == 50:
            ced = 20
        elif ced == 20:
            ced = 10
        elif ced == 10:
            ced = 1

        totced = 0

        if total == 0:
            break

print('FIM DO PROGRAMA')


"""
// e %
saque = int(input("Digite o valor que quer sacar: R$"))

s50 = saque // 50
saque = saque % 50

s20 = saque // 20
saque = saque % 20

s10 = saque // 10
saque = saque % 10

s1 = saque // 1

if s50 > 0:
    print(f"Total de {s50} cédulas de R$50")
if s20 > 0:
    print(f"Total de {s20} cédulas de R$20")
if s10 > 0:
    print(f"Total de {s10} cédulas de R$10")
if s1 > 0:
    print(f"Total de {s1} cédulas de R$1")

print("FIM DO PROGRAMA")
"""