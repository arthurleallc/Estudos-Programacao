#Jogo da Adivinhação v.1.0

from random import randint
from time import sleep
print("VOU PENSAR EM UM NÙMERO ENTRE 0 E 5")
comp=randint(0,5)
n=int(input("Em que número eu pensei? "))
print("PROCESSANDO...")
sleep(2)
if n == comp:
    print(f"PARABÉNS! Você conseguiu me vencer! Eu pensei no {comp}.")
else:
    print(f"Ganhei! Eu pensei no número {comp} e não no {n}")
