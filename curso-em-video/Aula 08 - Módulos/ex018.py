# Seno, Cosseno e Tangente

from math import radians, sin, cos, tan
angulo = float(input("Qual o valor do ângulo? "))

radiano = radians(angulo)

print(
    f"O ângulo de {angulo} tem seno de {sin(radiano):.2f}",
    f"O ângulo de {angulo} tem cosseno de {cos(radiano):.2f}",
    f"O ângulo de {angulo} tem tangente de {tan(radiano):.2f}",
    sep="\n"
)
