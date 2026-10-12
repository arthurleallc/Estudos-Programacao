"""
1. Concatenação de strings: Leia o primeiro nome e o sobrenome de uma pessoa e mostre o nome completo.
2. Multiplicação simples: Leia dois números e mostre o produto deles.
3. Divisão inteira e resto: Leia dois números e mostre a divisão inteira e o resto.
4. Potência: Leia um número e mostre o valor dele elevado ao quadrado e ao cubo.
5. Circunferência: Leia o raio de um círculo e calcule o comprimento da circunferência.
6. Conversão de reais para dólares: Leia um valor em reais e mostre o equivalente em dólares (use uma taxa fixa).
7. Conversão de segundos: Leia um valor em segundos e mostre quantas horas, minutos e segundos equivalem.
8. Volume do cubo: Leia a aresta de um cubo e calcule seu volume.
9. Volume da esfera: Leia o raio de uma esfera e calcule o volume usando math.pi.
10. Conversão de graus para radianos: Leia um ângulo em graus e converta para radianos com math.radians.
11. Conversão de radianos para graus: Leia um ângulo em radianos e converta para graus com math.degrees.
12. Funções trigonométricas: Leia um ângulo em graus e mostre seno, cosseno e tangente.
13. Perímetro do retângulo: Leia base e altura de um retângulo e calcule o perímetro.
14. Área do triângulo: Leia base e altura de um triângulo e calcule a área.
15. Conversão de velocidade: Leia uma velocidade em km/h e converta para m/s.
16. Conversão de litros para mililitros: Leia um valor em litros e converta para mililitros.
17. Conversão de dias para semanas: Leia um número de dias e mostre quantas semanas e diasequivalem.
18. Cálculo de IMC: Leia peso e altura e calcule o Índice de Massa Corporal.
19. Conversão de quilogramas para gramas: Leia um valor em kg e converta para gramas.
20. Conversão de anos para meses e dias: Leia a idade em anos e mostre a idade em meses e dias
(aproximando 1 ano = 365 dias).
"""

print("QUESTÃO 1 - Concatenação de string")
nome = input("Qual o seu nome? ")
sobrenome = input("Qual o seu sobrenome? ")

print(f"Olá {nome} {sobrenome}.")
print()


print("QUESTÃO 2 - Multiplicação simples")
numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))

print(f"O produto de {numero1} e {numero2} é {numero1 * numero2}.")
print()


print("QUESTÃO 3 - Divisão inteira e resto")
numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))

divisao_inteira = numero1 // numero2
modulo = numero1 % numero2

print(f"A divisão inteira de {numero1} e {numero2} é {divisao_inteira}\n"
      f"O resto da divisão (módulo) de {numero1} e {numero2} é {modulo}"
      )
print()


print("QUESTÃO 4 - Potência")
numero1 = int(input("Digite um número: "))

quadrado = numero1 ** 2
cubo = numero1 ** 3

print(f"{numero1} elevado ao quadrado, fica: {quadrado}\n"
      f"{numero1} elevado ao cubo, fica: {cubo}.")
print()


from math import pi
print("QUESTÃO 5 - Circunferência")

raio = float(input("Digite o valor do raio do círculo: "))
circunferencia = 2 * pi * raio

print(f"O comprimento da circunferência do círculo é: {circunferencia:.1f}.")
print()


print("QUESTÃO 6 - Conversão de reais para dólares")
reais = float(input("Digite o valor em reais: R$"))
dolares = reais * 5.15
print(f"R${reais:.2f} convertido para dólares é: {dolares:.2f}.")
print()


print("QUESTÃO 7 - Conversão de segundos")
segundos = int(input("Digite um valor em segundos: "))

print(f"O valor equivale à: ",
      f"{segundos // 3600} horas",
      f"{segundos // 60 % 60} minutos",
      f"{segundos % 60} segundos",
      sep="\n"
      )
print()

print("QUESTÃO 8 - Volume do cubo")
aresta = float(input("Digite o valor da aresta: "))
volume = aresta ** 3

print(f"O volume do cubo é {volume:.1f}.")
print()


from math import pi
print("QUESTÃO 9 - Volume da esfera")
raio = float(input("Digite o valor do raio: "))
volume = 4 / 3 * pi * raio ** 3

print(f"O volume da esfera é {volume:.1f}.")
print()


from math import radians
print("QUESTÃO 10 - Conversão de graus para radianos")
graus = int(input("Digite uma quantidade de graus: "))
radianos = radians(graus)

print(f"O valor {graus} em graus, convertido para radiano, fica: {radianos:.2f}.")
print()


from math import degrees
print("QUESTÃO 11 - Conversão de radianos para graus")
radianos = float(input("Digite uma quantidade de radiano: "))
graus = degrees(radianos)

print(f"O valor {radianos} em radianos, convertido para graus, fica: {graus:.2f}.")
print()


from math import radians, sin, cos, tan
print("QUESTÃO 12 - Funções trigonométricas")
graus = int(input("Digite um ângulo, em graus: "))
radianos = radians(graus)

print(f"O ângulo de {graus:.2f} tem: ",
      f"Seno = {sin(radianos):.2f}",
      f"Cosseno = {cos(radianos):.2f}",
      f"Tangente = {tan(radianos):.2f}",
      sep="\n"
)
print()


print("QUESTÃO 13 - Perímetro do retângulo")
base = int(input("Digite o valor da base: "))
altura = int(input("Digite o valor da altura: "))

perimetro = (base * 2) + (altura * 2)

print(f"O perímetro do retângulo é: {perimetro}.")
print()


print("QUESTÃO 14 - Área do triângulo")
base = int(input("Digite o valor da base: "))
altura = int(input("Digite o valor da altura: "))

area = (base * altura) / 2

print(f"A área do triângulo é: {area}.")
print()


print("QUESTÃO 15 - Conversão de velocidade")
velocidade = int(input("Digite um valor em km/h: "))

metrosporsegundos = velocidade / 3.6

print(f"O valor em km/h, convertido para m/s, fica: {metrosporsegundos:.1f}.")
print()


print("QUESTÃO 16 - Conversão de litros para mililitros")
litros = float(input("Digite um valor em litros: "))

mililitros = litros * 1000

print(f"O valor em litros, convertido para mililitros, fica: {mililitros:.1f}.")
print()


print("QUESTÃO 17 - Conversão de dias para semanas")
dias = int(input("Digite um valor em dias: "))

semana = dias // 7
diasrestantes = dias % 7

print(f"O valor {dias} em dias, equivalem à: {semana} semanas e {diasrestantes} dias.")
print()


print("QUESTÃO 18 - Cálculo de IMC")
peso = float(input("Digite o seu peso, em kg: "))
altura = float(input("Digite a sua altura, em m: "))

imc = peso / (altura ** 2)

print(f"Seu imc é: {imc:.1f}.")
print()


print("QUESTÃO 19 - Conversão de quilogramas para gramas")
quilograma = float(input("Digite um valor em kg: "))

gramas = quilograma * 1000

print(f"O valor em quilograma, convertido para gramas, fica: {gramas}.")
print()


print("QUESTÃO 20 - Conversão de anos para meses e dias") #Leia a idade em anos e mostre a idade em meses e dias (aproximando 1 ano = 365 dias)."""
anos = int(input("Digite um valor, em anos: "))

diastotais = anos * 365
meses = diastotais // 30
dias = diastotais % 30

print(f"O valor {anos} em anos, equivalem à: {meses} meses e {dias} dias.")
print()


print("FIM DA LISTA")
