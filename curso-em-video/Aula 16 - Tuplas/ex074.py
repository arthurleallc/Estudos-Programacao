# Maior e menor valores em Tupla

from random import randint

numeros = tuple(randint(0, 10) for c in range(5))

print("Os valores sorteados foram:", end=" ")
for n in numeros:
    print(n, end=" ")

print()
print(f"O menor valor sorteado: {min(numeros)}")
print(f"O maior valor sorteado: {max(numeros)}")
