"""
1. Soma de dois números: Leia dois números e mostre a soma deles.
2. Multiplicação de dois números: Leia dois números e mostre a multiplicação deles.
3. Média aritmética: Leia três números e calcule a média aritmética deles.
4. Resto da divisão: Leia um número e mostre o resto da divisão inteira dele por 3.
5. Potência: Leia um número e mostre o valor dele elevado ao cubo.
6. Raiz quadrada: Leia um número e mostre a raiz quadrada dele.
7. Raiz cúbica: Leia um número e mostre a raiz cúbica dele.
"""

print("EXERCÍCIO 1")
nota1 = int(input("Digite o primeiro número: "))
nota2 = int(input("Digite o segundo número: "))

soma = nota1 + nota2

print(f"A soma de {nota1} + {nota2} é {soma}")
print()


print("EXERCÍCIO 2")
nota1 = float(input("Digite o primeiro número: "))
nota2 = float(input("Digite o segundo número: "))

multiplicacao = nota1 * nota2

print(f"A multiplicação de {nota1:.2f} e {nota2:.2f} é {multiplicacao:.2f}")
print()


print("EXERCÍCIO 3")
nota1 = float(input("Digite o primeiro número: "))
nota2 = float(input("Digite o segundo número: "))
nota3 = float(input("Digite o terceiro número: "))

media = (nota1 + nota2 + nota3) / 3

print(f"A média de {nota1:.2f}, {nota2:.2f} e {nota3:.2f} é {media:.2f}")
print()


print("EXERCÍCIO 4")
nota1 = int(input("Digite um número: "))

modulo = nota1 % 3

print(f"O módulo (resto da divisão inteira) de {nota1} é {modulo}")
print()


print("EXERCÍCIO 5")
nota1 = int(input("Digite um número: "))

cubo = nota1 ** 3

print(f"O cubo de {nota1} é {cubo}")
print()


print("EXERCÍCIO 6")
nota1 = int(input("Digite um número: "))

raizquadrada = nota1 ** 0.5

print(f"A raiz quadrada de {nota1} é {raizquadrada:.2f}")
print()


print("EXERCÍCIO 7")
nota1 = int(input("Digite um número: "))

raizcubica = nota1 ** (1/3)

print(f"A raiz cúbica de {nota1} é {raizcubica:.2f}")
print()

print("FIM DA LISTA")
