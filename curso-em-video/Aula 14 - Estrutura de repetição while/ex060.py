# Cálculo do Fatorial

# factorial
from math import factorial

num = int(input("Digite um número para calcular seu fatorial: "))

print(f"{num}! = ", end="")

for c in range(num, 0, -1):
    print(c, end="")

    if c > 1:
        print(" x ", end="")

print(f" = {factorial(num)}")


# for
num = int(input("Digite um número para calcular seu fatorial: "))
mult = 1

print(f"{num}! = ", end="")
for c in range(num, 0, -1):
    mult *= c

    print(c, end="")

    if c > 1:
        print(" x ", end="")

print(f" = {mult}")


# while
num = int(input("Digite um número para calcular seu fatorial: "))
mult = 1
c = num

print(f"{num}! = ", end="")
while c > 0:
    mult *= c

    print(c, end="")

    if c > 1:
        print(" x ", end="")
    c -= 1

print(f" = {mult}")
