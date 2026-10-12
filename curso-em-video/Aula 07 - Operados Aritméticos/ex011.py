# Pintando parede

comprimento = float(input("Digite o comprimento da parede, em metros: "))
altura = float(input("Digite a altura da parede, em metros: "))

area = comprimento * altura
tinta = area / 2

print(f"A sua parede tem a dimensão {comprimento} x {altura} e sua área é {area:.2f} m²")
print(f"Para pintar essa parede, você precisará de {tinta:.2f} litros de tinta")
