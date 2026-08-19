#Catetos e hipotenusa

from math import hypot
co=float(input("Qual é o comprimento do cateto oposto? "))
ca=float(input("Qual é o comprimento do cateto adjacente? "))
#print(f"O comprimento da hipotenusa dos ângulos {co} e {ca} é {(co**2+ca**2)**0.5:.2f}")
print(f"O comprimento da hipotenusa dos ângulos {co} e {ca} é {hypot(co,ca):.2f}")
