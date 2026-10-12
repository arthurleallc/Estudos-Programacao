"""
1. Mensagem simples: Escreva um programa que mostre na tela a frase: "Bem-vindo ao mundo da programação!".
2. Variáveis básicas: Crie três variáveis (nome, idade, curso) e exiba seus valores formatados em uma frase.
3. Entrada de dados: Peça ao usuário seu nome e idade, e mostre: "Olá, [nome], você tem [idade] anos.".
4. Soma de números: Leia dois números e mostre a soma deles.
5. Média aritmética: Leia três notas e calcule a média.
6. Área do círculo: Peça o raio de um círculo e calcule a área usando math.pi.
7. Raiz quadrada: Leia um número e mostre sua raiz quadrada usando math.sqrt.
8. Conversão de temperatura: Leia uma temperatura em Celsius e converta para Fahrenheit.
9. Maior número: Leia dois números e mostre qual é o maior.
10. Par ou ímpar: Leia um número e diga se ele é par ou ímpar.
11. Positivo ou negativo: Leia um número e informe se ele é positivo, negativo ou zero.
12. Tabuada: Leia um número e mostre sua tabuada de 1 a 10.
13. Conversão de metros: Leia um valor em metros e converta para centímetros e milímetros.
14. Hipotenusa: Leia os catetos de um triângulo retângulo e calcule a hipotenusa usando math.hypot.
15. Idade futura: Leia a idade atual de uma pessoa e mostre quantos anos ela terá daqui a 10 anos.
16. Salário reajustado: Leia o salário de um funcionário e calcule o novo salário com aumento de 15%.
17. Conversão de horas: Leia um valor em horas e converta para minutos e segundos.
18. Quadrado perfeito: Leia um número e mostre se ele é um quadrado perfeito (use math.sqrt).
19. Cálculo de desconto: Leia o preço de um produto e calcule o valor com 10% de desconto.
20. Equação do segundo grau: Leia os coeficientes A, B, C e calcule as raízes da equação quadrática
usando a fórmula de Bhaskara.
"""

print("QUESTÃO 1 - Mensagem simples")
print("Bem-vindo ao mundo da programação!")
print()


print("QUESTÃO 2 - Variáveis básicas")
nome = "Arthur Leal"
idade = 18
curso = "Análise e Desenvolvimento de Sistemas"

print(f"Olá, me chamo {nome}, tenho {idade} anos e faço o curso de {curso} no IFPB.")
print()


print("QUESTÃO 3 - Entrada de dados")
nome = input("Qual o seu nome? ")
idade = input("Qual sua idade? ")

print(f"Olá, {nome}, você tem {idade} anos.")
print()


print("QUESTÃO 4 - Soma de números")
numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))

print(f"A soma de {numero1} e {numero2} é {numero1 + numero2}")
print()


print("QUESTÃO 5 - Média aritmética")
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

print(f"A média de {nota1}, {nota2} e {nota3} é {(nota1 + nota2 + nota3) / 3:.2f}")
print()


from math import pi

print("QUESTÃO 6 - Área do círculo")
raio = int(input("Digite o raio do círculo: "))

print(f"A área do círculo é {pi * raio ** 2:.2f}")
print()


from math import sqrt

print("QUESTÃO 7 - Raiz quadrada")
numero = float(input("Digite um número: "))

print(f"A raiz quadrada de {numero} é {sqrt(numero):.2f}")
print()


print("QUESTÃO 8 - Conversão de temperatura")
temperatura = int(input("Qual a temperatura em °C? "))

print(f"A temperatura {temperatura}°C é a mesma que {((temperatura * 9) / 5) + 32}°F")
print()


print("QUESTÃO 9 - Maior número")
numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))

if numero1 > numero2:
    print("O primeiro valor é maior!")
elif numero1 < numero2:
    print("O segundo valor é maior!")
else:
    print("Os valores são iguais!")
print()


print("QUESTÃO 10 - Par ou ímpar")
numero = int(input("Digite um número: "))

if numero % 2 == 0:
    print(f"O número {numero} é par!")
else:
    print(f"O número {numero} é ímpar!")
print()


print("QUESTÃO 11 - Positivo ou negativo")
numero = int(input("Digite um número: "))

if numero > 0:
    print(f"O número {numero} é positivo")
elif numero < 0:
    print(f"O número {numero} é negativo")
else:
    print("O número é 0")
print()


print("QUESTÃO 12 - Tabuada")
numero = int(input("Digite um número: "))

print(
    f"{numero} * 1 = {numero * 1}",
    f"{numero} * 2 = {numero * 2}",
    f"{numero} * 3 = {numero * 3}",
    f"{numero} * 4 = {numero * 4}",
    f"{numero} * 5 = {numero * 5}",
    f"{numero} * 6 = {numero * 6}",
    f"{numero} * 7 = {numero * 7}",
    f"{numero} * 8 = {numero * 8}",
    f"{numero} * 9 = {numero * 9}",
    f"{numero} * 10 = {numero * 10}",
    sep="\n"
)
print()


print("QUESTÃO 13 - Conversão de metros")
metros = int(input("Digite um valor em metros: "))

print(
    f"O valor {metros} em metros fica:",
    f"{metros * 100} cm",
    f"{metros * 1000} mm",
    sep="\n"
)
print()


from math import hypot

print("QUESTÃO 14 - Hipotenusa")
cateto_oposto = int(input("Digite o valor do cateto oposto: "))
cateto_adjacente = int(input("Digite o valor do cateto adjacente: "))

print(
    f"A hipotenusa dos catetos {cateto_oposto} e {cateto_adjacente} "
    f"é {hypot(cateto_oposto, cateto_adjacente):.2f}"
)
print()


print("QUESTÃO 15 - Idade futura")
idade = int(input("Qual sua idade? "))

print(f"Você terá {idade + 10} anos daqui a 10 anos!")
print()


print("QUESTÃO 16 - Salário reajustado")
salario = float(input("Digite o seu salário: "))

print(f"O salário R${salario:.2f} com aumento de 15%, fica R${salario + (salario * 0.15):.2f}")
print()


print("QUESTÃO 17 - Conversão de horas")
horas = int(input("Digite um valor, em horas: "))

print(
    f"O valor {horas}, em horas, fica:",
    f"{horas * 60} minutos",
    f"{horas * 3600} segundos",
    sep="\n"
)
print()


from math import sqrt

print("QUESTÃO 18 - Quadrado perfeito")
numero = int(input("Digite um número: "))
raiz = sqrt(numero)

if raiz == int(raiz):
    print(f"O número {numero} é um quadrado perfeito!")
else:
    print(f"O número {numero} não é um quadrado perfeito!")
print()


print("QUESTÃO 19 - Cálculo de desconto")
preco = float(input("Digite o valor do produto: R$"))

print(f"O produto com 10% de desconto fica: R${preco - (0.10 * preco):.2f}")
print()


from math import sqrt

print("QUESTÃO 20 - Equação do segundo grau")

a = float(input("Digite o primeiro valor: "))
b = float(input("Digite o segundo valor: "))
c = float(input("Digite o terceiro valor: "))

delta = b ** 2 - 4 * a * c

if delta > 0:
    raiz1 = (-b + sqrt(delta)) / (2 * a)
    raiz2 = (-b - sqrt(delta)) / (2 * a)

    print(
        "As raízes da equação do segundo grau são:",
        f"Raiz 1: {raiz1:.2f}",
        f"Raiz 2: {raiz2:.2f}",
        sep="\n"
    )

elif delta == 0:
    raiz = -b / (2 * a)

    print(f"A equação possui uma raiz real: {raiz:.2f}")

else:
    print("A equação não possui raízes reais.")
print()


print("FIM DA LISTA")
