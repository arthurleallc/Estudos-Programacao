"""
1. Leia um número inteiro e informe se ele é par ou ímpar.
2. Receba dois números e mostre qual é o maior.
3. Leia um número e informe se ele é positivo, negativo ou igual a zero.
4. Solicite duas notas e informe se o aluno está aprovado (média ≥ 7) ou reprovado.
5. Pergunte a idade e informe se a pessoa pode votar (≥ 16 anos).
6. Pergunte a idade e informe se a pessoa é maior de idade (≥ 18 anos).
7. Receba três lados e verifique se podem formar um triângulo (soma de dois lados >terceiro).
8. Se for triângulo, classifique como equilátero, isósceles ou escaleno.
9. Receba uma nota de 0 a 10 e atribua conceito: A (≥9), B (≥7), C (≥5), D (<5).
10. Receba três números e mostre o maior deles.
11. Receba três números e mostre o menor deles.
12. Verifique se um número está entre 10 e 50.
13. Receba um ano e informe se é bissexto (divisível por 4 e não por 100, ou divisível por 400).
14. Receba dois números e uma operação (+, -, *, /) e mostre o resultado.
15. Pergunte a idade e informe se a pessoa pode responder criminalmente (≥ 18 anos).
16. Receba o preço e aplique desconto de 10% se for maior que R$100.
17. Solicite uma senha e verifique se é igual a "1234".
18. Receba um número de 1 a 7 e informe o dia correspondente (1=Domingo, 2=Segunda...).
19. Pergunte a idade e informe se pode tirar carteira de motorista (≥ 18 anos).
20. Receba a temperatura e classifique: frio (<15), agradável (15–25), quente (>25).
21. Verifique se um número é múltiplo de 5.
22. Informe se o número é divisível por 3 e por 7 ao mesmo tempo.
23. Pergunte a idade e informe se pode consumir bebida alcoólica (≥ 18 anos).
24. Solicite usuário e senha e valide se ambos estão corretos.
25. Calcule o IMC e classifique: abaixo do peso, normal, sobrepeso, obesidade.
26. Receba uma letra e informe se é vogal ou consoante.
27. Verifique se um número está entre 100 e 200.
28. Receba dois preços e informe qual produto é mais barato.
29. Informe se um número é múltiplo de outro.
30. Receba uma nota e informe se o aluno está aprovado, recuperação ou reprovado.
31. Verifique se um número é primo apenas para os casos básicos (2, 3, 5, 7).
32. Pergunte a idade e informe se já pode se aposentar (≥ 65 anos).
33. Receba a velocidade de um carro e classifique: dentro do limite (≤ 80), acima do limite (>80).
34. Informe se o número é par e positivo ao mesmo tempo.
35. Pergunte a idade e informe se pode assistir a um filme com classificação 18 anos.
36. Receba uma letra e informe se está em maiúscula ou minúscula.
37. Receba dois salários e informe quem ganha mais.
38. Verifique se um número é quadrado perfeito (ex.: 4, 9, 16).
39. Classifique a idade em criança (≤12), adolescente (13–17), adulto (18–59), idoso (≥60).
40. Informe se o número é múltiplo de 2 ou de 3.
"""

print("QUESTÃO 1")
num = int(input("Digite um número: "))

if num % 2 == 0:
    print(f"{num} é par.")
else:
    print(f"{num} é ímpar.")
print()


print("QUESTÃO 2")
num1 = int(input("Digite o primeiro valor: "))
num2 = int(input("Digite o segundo valor: "))

if num1 > num2:
    print(f"{num1} é maior.")
elif num1 < num2:
    print(f"{num2} é maior.")
else:
    print("São iguais.")
print()


print("QUESTÃO 3")
num = int(input("Digite o primeiro número: "))

if num > 0:
    print(f"{num} é positivo.")
elif num < 0:
    print(f"{num} é negativo.")
else:
    print("É igual a zero.")
print()


print("QUESTÃO 4")
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2

if media >= 7:
    print("O aluno está aprovado.")
else:
    print("O aluno está reprovado.")
print()


print("QUESTÃO 5")
idade = int(input("Sua idade: "))

if idade >= 16:
    print("Pode votar.")
else:
    print("Não pode votar.")
print()


print("QUESTÃO 6")
idade = int(input("Digite sua idade: "))

if idade >= 18:
    print("Você é de maior.")
else:
    print("Você é de menor.")
print()


print("QUESTÃO 7")
seg1 = float(input("Digite o primeiro segmento: "))
seg2 = float(input("Digite o segundo segmento: "))
seg3 = float(input("Digite o terceiro segmento: "))

if seg1 < seg2 + seg3 and seg2 < seg1 + seg3 and seg3 < seg1 + seg2:
    print("Podem formar um triângulo.")
else:
    print("Não podem formar um triângulo.")
print()


print("QUESTÃO 8")
seg1 = float(input("Digite o primeiro segmento: "))
seg2 = float(input("Digite o segundo segmento: "))
seg3 = float(input("Digite o terceiro segmento: "))

if seg1 < seg2 + seg3 and seg2 < seg1 + seg3 and seg3 < seg1 + seg2:
    if seg1 == seg2 == seg3:
        print("Equilátero.")
    elif seg1 == seg2 or seg2 == seg3 or seg1 == seg3:
        print("Isósceles.")
    else:
        print("Escaleno.")
else:
    print("Não podem formar um triângulo.")
print()


print("QUESTÃO 9")
num = float(input("Digite um número de 0 a 10: "))

if num >= 9:
    print("A")
elif num >= 7:
    print("B")
elif num >= 5:
    print("C")
else:
    print("D")
print()


print("QUESTÃO 10")
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
num3 = float(input("Digite o terceiro número: "))

maior = num1

if num2 > maior:
    maior = num2
if num3 > maior:
    maior = num3

print(maior)
print()


print("QUESTÃO 11")
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
num3 = float(input("Digite o terceiro número: "))

menor = num1

if num2 < menor:
    menor = num2
if num3 < menor:
    menor = num3

print(menor)
print()


print("QUESTÃO 12")
num = int(input("Digite um número: "))

if 10 <= num <= 50:
    print("Está entre 10 e 50.")
else:
    print("Não está entre 10 e 50.")
print()


print("QUESTÃO 13")
ano = int(input("Digite um ano: "))

if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print("É um ano bissexto.")
else:
    print("Não é um ano bissexto.")
print()


print("QUESTÃO 14")
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
op = input("Digite uma operação (+, -, *, /): ")

if op == "+":
    print(f"{num1} {op} {num2} = {num1 + num2}")
elif op == "-":
    print(f"{num1} {op} {num2} = {num1 - num2}")
elif op == "*":
    print(f"{num1} {op} {num2} = {num1 * num2}")
elif op == "/":
    if num2 != 0:
        print(f"{num1} {op} {num2} = {num1 / num2}")
    else:
        print("Não é possível dividir por zero.")
else:
    print("Operação inválida.")
print()


print("QUESTÃO 15")
idade = int(input("Digite sua idade: "))

if idade >= 18:
    print("Pode responder criminalmente.")
else:
    print("Não pode responder criminalmente.")
print()


print("QUESTÃO 16")
preco = float(input("Digite o preço: R$"))

if preco > 100:
    print(f"O valor ficou: R${preco - (preco * 0.10):.2f}.")
else:
    print(f"O valor ficou: R${preco:.2f}.")
print()


print("QUESTÃO 17")
senha = input("Digite uma senha: ")

if senha == "1234":
    print("Senha correta.")
else:
    print("Senha incorreta.")
print()


print("QUESTÃO 18")
num = int(input("Digite um número entre 1 e 7: "))

if num == 1:
    print("Domingo.")
elif num == 2:
    print("Segunda.")
elif num == 3:
    print("Terça.")
elif num == 4:
    print("Quarta.")
elif num == 5:
    print("Quinta.")
elif num == 6:
    print("Sexta.")
elif num == 7:
    print("Sábado.")
else:
    print("Número inválido.")
print()


print("QUESTÃO 19")
idade = int(input("Digite sua idade: "))

if idade >= 18:
    print("Pode tirar carteira de motorista.")
else:
    print("Não pode tirar carteira de motorista.")
print()


print("QUESTÃO 20")
temp = float(input("Digite a temperatura, em °C: "))

if temp < 15:
    print("Frio.")
elif 15 <= temp <= 25:
    print("Agradável.")
else:
    print("Quente.")
print()


print("QUESTÃO 21")
num = int(input("Digite um número: "))

if num % 5 == 0:
    print("É múltiplo de 5.")
else:
    print("Não é múltiplo de 5.")
print()


print("QUESTÃO 22")
num = int(input("Digite um número: "))

if num % 3 == 0 and num % 7 == 0:
    print("É divisível por 3 e 7.")
else:
    print("Não é divisível por 3 e 7.")
print()


print("QUESTÃO 23")
idade = int(input("Digite sua idade: "))

if idade >= 18:
    print("Pode consumir bebida alcoólica.")
else:
    print("Não pode consumir bebida alcoólica.")
print()


print("QUESTÃO 24")
usuario = input("Digite o usuário: ")
senha = int(input("Digite a senha: "))

if usuario == "admin" and senha == 1234:
    print("Usuário e senha corretos.")
else:
    print("Usuário ou senha incorretos.")
print()


print("QUESTÃO 25")
peso = float(input("Digite seu peso: "))
altura = float(input("Digite sua altura: "))

imc = peso / (altura ** 2)

if imc < 18.5:
    print("Abaixo do peso.")
elif imc < 25:
    print("Peso adequado.")
elif imc < 30:
    print("Sobrepeso.")
elif imc < 35:
    print("Obesidade grau 1.")
elif imc < 40:
    print("Obesidade grau 2.")
elif imc >= 40:
    print("Obesidade grau 3.")
print()


print("QUESTÃO 26")
letra = input("Digite uma letra: ").upper()

if letra == "A" or letra == "E" or letra == "I" or letra == "O" or letra == "U":
    print("É vogal.")
else:
    print("É consoante.")
print()


print("QUESTÃO 27")
n = int(input("Digite um número: "))

if 100 <= n <= 200:
    print("Está entre 100 e 200.")
else:
    print("Não está entre 100 e 200.")
print()


print("QUESTÃO 28")
prod1 = int(input("Digite o preço do primeiro produto: "))
prod2 = int(input("Digite o preço do segundo produto: "))

if prod1 < prod2:
    print("O primeiro preço é mais barato.")
elif prod1 > prod2:
    print("O segundo preço é mais barato.")
else:
    print("Os dois produtos tem o mesmo valor.")
print()


print("QUESTÃO 29")
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

if num1 == 0 or num2 == 0:
    print("Não é possível verificar com zero.")
elif num1 % num2 == 0 or num2 % num1 == 0:
    print("São múltiplos")
else:
    print("Não são múltiplos")
print()


print("QUESTÃO 30")
nota = int(input("Digite a nota do aluno: "))

if nota < 4:
    print("Reprovado.")
elif nota < 7:
    print("Recuperação.")
elif nota >= 7:
    print("Aprovado.")
print()


print("QUESTÃO 31")
num = int(input("Digite um número: "))

if num == 2 or num == 3 or num == 5 or num == 7:
    print("É primo.")
else:
    print("Não é primo.")
print()


print("QUESTÃO 32")
idade = int(input("Digite sua idade: "))

if idade >= 65:
    print("Pode se aposentar.")
else:
    print("Não pode se aposentar.")
print()


print("QUESTÃO 33")
vel = int(input("Digite a velocidade do automóvel, em Km/h: "))

if vel <= 80:
    print("Dentro do limite.")
else:
    print("Acima do limite.")
print()


print("QUESTÃO 34")
num = int(input("Digite um número: "))

if num % 2 == 0 and num > 0:
    print("É par e positivo.")
else:
    print("Não é par ou positivo.")
print()


print("QUESTÃO 35")
idade = int(input("Digite sua idade: "))

if idade >= 18:
    print("Liberado assistir o filme com classificação +18.")
else:
    print("Não é liberado assistir o filme com classificação +18.")
print()


print("QUESTÃO 36")
letra = input("Digite uma letra: ")

if letra.islower():
    print("É minúscula.")
elif letra.isupper():
    print("É maiúscula.")
else:
    print("Digite uma letra válida.")
print()


print("QUESTÃO 37")
sal1 = float(input("Digite o primeiro salário: "))
sal2 = float(input("Digite o segundo salário: "))

if sal1 > sal2:
    print("O primeiro recebe mais.")
elif sal1 < sal2:
    print("O segundo recebe mais.")
else:
    print("Os dois recebem o mesmo salário.")
print()


from math import sqrt
print("QUESTÃO 38")
num = int(input("Digite um número: "))

if num >= 0:
    raiz = sqrt(num)
    if raiz == int(raiz):
        print("É quadrado perfeito.")
    else:
        print("Não é quadrado perfeito.")
else:
    print("Não é quadrado perfeito.")
print()


print("QUESTÃO 39")
idade = int(input("Digite sua idade: "))

if idade < 13:
    print("Criança.")
elif idade < 18:
    print("Adolescente.")
elif idade < 60:
    print("Adulto.")
elif idade >= 60:
    print("Idoso.")
print()


print("QUESTÃO 40")
num = int(input("Digite um número: "))

if num % 2 == 0 or num % 3 == 0:
    print("É múltiplo de 2 ou 3.")
else:
    print("Não é múltiplo de 2 ou 3.")
print()


print("FIM DA LISTA")
