# Jogo da Adivinhação v1.0

from random import randint
from time import sleep

print("VOU PENSAR EM UM NÚMERO ENTRE 0 E 5")

computador = randint(0, 5)
jogador = int(input("Em que número eu pensei? "))

print("PROCESSANDO...")
sleep(2)

if jogador == computador:
    print(f"PARABÉNS! Você conseguiu me vencer! Eu pensei no {computador}.")
else:
    print(f"Ganhei! Eu pensei no número {computador} e não no {jogador}.")
