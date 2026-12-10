"""
1. Série de Fibonacci: Escreva uma função que retorne o i-ésimo elemento da série de Fibonacci e um programa que leia
números até receber -1.
2. Soma de uma PA: Escreva uma função recursiva que calcule a soma dos termos de uma Progressão Aritmética (PA).
3. Potenciação: Escreva uma função recursiva que calcule a elevado a b (aᵇ).
4. Inverter string: Escreva uma função recursiva que receba uma string e retorne ela invertida.
5. Palíndromo: Escreva uma função recursiva que verifique se uma string é um palíndromo.
6. Soma dos dígitos: Escreva uma função recursiva que receba um número inteiro positivo e retorne a soma de seus
dígitos.
7. Contagem de ocorrências de um dígito: Escreva uma função recursiva que conte quantas vezes um dígito aparece em um
número inteiro.
8. Soma recursiva de números primos: Crie uma função recursiva que receba um número inteiro positivo e retorne a soma
de todos os números primos de 0 até ele.
9. Contagem de dígitos: Crie uma função recursiva que receba um número inteiro e retorne a quantidade de dígitos
que ele possui.
10. Máximo Divisor Comum (MDC): Crie uma função recursiva que calcule o MDC entre dois números utilizando o algoritmo
de Euclides.
11. Produto de string: Crie uma função recursiva que receba uma string formada apenas por números e retorne o produto
de todos os seus dígitos.
12. Contagem de vogais e espaços: Crie uma função recursiva que receba uma string e conte quantas vogais e quantos
espaços existem nela.
"""

print("QUESTÃO 01")
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1 or n == 2:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

n = int(input("Digite um número inteiro: "))
while n > -1:
    print(fibonacci(n))
    n = int(input("Digite um número inteiro: "))

print("QUESTÃO 02")
def pa (n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return pa(n * 2) + pa(n * 3)

n = int(input("Digite um número inteiro: "))
while n >= 0:
    print(pa(n))
    n = int(input("Digite um número inteiro: "))

print("QUESTÃO 03")
print("QUESTÃO 04")
print("QUESTÃO 05")
print("QUESTÃO 06")
print("QUESTÃO 07")
print("QUESTÃO 08")
print("QUESTÃO 09")
print("QUESTÃO 10")
print("QUESTÃO 11")
print("QUESTÃO 12")


def contar(texto):
    # Caso base: se a string estiver vazia
    if texto == "":
        return 0, 0

    # Analisa o primeiro caractere
    vogais = 0
    espacos = 0

    if texto[0].lower() in "aeiou":
        vogais = 1

    if texto[0] == " ":
        espacos = 1

    # Chamada recursiva para o restante da string
    v, e = contar(texto[1:])

    return vogais + v, espacos + e


# Programa principal
frase = input("Digite uma frase: ")

vogais, espacos = contar(frase)

print("Quantidade de vogais:", vogais)
print("Quantidade de espaços:", espacos)

