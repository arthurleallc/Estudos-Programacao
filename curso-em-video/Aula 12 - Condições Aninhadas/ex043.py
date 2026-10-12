# Índice de Massa Corporal

peso = float(input("Digite seu peso, em Kg: "))
altura = float(input("Digite sua altura, em m: "))

imc = peso / (altura ** 2)

if imc < 18.5:
    categ  = "Abaixo do peso"
elif imc < 25:
    categ = "Peso ideal"
elif imc < 30:
    categ = "Sobrepeso"
elif imc < 40:
    categ = "Obesidade"
else:
    categ = "Obesidade mórbida"

print(f"O IMC desse indivíduo é: {imc:.1f}.\n"
      f"Seu status é: {categ}")
