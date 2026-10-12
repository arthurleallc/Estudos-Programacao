# Catetos e hipotenusa

from math import hypot
cateto_oposto = float(input("Qual é o comprimento do cateto oposto? "))
cateto_adjacente = float(input("Qual é o comprimento do cateto adjacente? "))

print(
    f"O comprimento da hipotenusa dos catetos {cateto_oposto} e {cateto_adjacente} "
    f"é {hypot(cateto_oposto, cateto_adjacente):.2f}"
)