"""
1. Escreva um algoritmo que imprima na tela “Eu gosto de algoritmos” 50 vezes.
2. Escreva um algoritmo que imprima na tela os números de 101 a 200.
3. Escreva um algoritmo que imprima na tela os números de 300 a 201.
4. Escreva um algoritmo que imprima a raiz quadrada dos números de 50 a 100.
5. Um número par é um número inteiro que pode ser escrito na forma 2n e n é inteiro. Escreva um algoritmo que
imprima os 200 primeiros números pares, iniciando do 2.
6. Dizemos que um número natural é triangular se ele é produto de três números naturais consecutivos.
Exemplo: 120 é triangular, pois 4 × 5 × 6 = 120. Escreva um algoritmo que imprima os 10 primeiros números triangulares.
"""

print("QUESTÃO 1")
for a in range (1, 51):
    print("Eu gosto de algoritmos")
print()


print("QUESTÃO 2")
for b in range (101, 201):
    print(b)
print()


print("QUESTÃO 3")
for c in range (300, 200, -1):
    print(c)
print()


print("QUESTÃO 4")
from math import sqrt

for d in range (50, 101):
    print(f"{sqrt(d):.2f}")
print()


print("QUESTÃO 5")
for e in range (2, 401, 2):
    print(e)
print()


print("QUESTÃO 6")
for f in range(1, 11):
    print(f * (f + 1) * (f + 2))
print()


print("FIM DA LISTA")
