#Pintando parede

c=float(input("Digite o comprimento da parede, em metros: "))
a=float(input("Digite a altura da parede, em metros: "))
print(f"A sua parede tem a dimensão {c}x{a} e sua área é {c*a:.2f}m²")
print(f"Para pintar essa parede, você precisará de {(c*a)/2:.2f} litros de tinta")
