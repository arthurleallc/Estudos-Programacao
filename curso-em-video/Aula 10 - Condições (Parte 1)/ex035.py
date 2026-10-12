# Analisando Triângulo v1.0

segm1 = float(input("Primeiro segmento: "))
segm2 = float(input("Segundo segmento: "))
segm3 = float(input("Terceiro segmento: "))

if segm1 < segm2 + segm3 and segm2 < segm1 + segm3 and segm3 < segm1 + segm2:
    print("Os segmentos acima podem formar um triângulo")
else:
    print("Os segmentos acima não podem formar um triângulo")


