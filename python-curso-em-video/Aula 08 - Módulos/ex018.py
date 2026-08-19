#Seno, Cosseno e Tangente

from math import radians, sin, cos, tan
a=float(input("Qual o valor do ângulo? "))
print(f"O ângulo de {a} tem seno de {sin(radians(a)):.2f}\nO ângulo de {a} tem cosseno de {cos(radians(a)):.2f}\nO ângulo de {a} tem tangente de {tan(radians(a)):.2f}")
