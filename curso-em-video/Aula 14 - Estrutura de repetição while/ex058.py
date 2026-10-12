# Jogo da Adivinhação v2.0

from random import randint

cont = 1
print("VOU PENSAR EM UM NÚMERO ENTRE 0 E 10")

computador = randint(0, 10)
jogador = int(input("Digite seu palpite: "))
while jogador != computador:
    if jogador < computador:
        jogador = int(input("Mais, tente novamente: "))
        cont += 1
    elif jogador > computador:
        jogador = int(input("Menos, tente novamente: "))
        cont += 1

print(f"PARABÉNS! Você acertou com {cont} tentativas.")
