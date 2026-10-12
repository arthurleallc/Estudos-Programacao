# Analisando Triângulos v2.0

segm1 = int(input("Digite o primeiro segmento: "))
segm2 = int(input("Digite o segundo segmento: "))
segm3 = int(input("Digite o terceiro segmento: "))

if segm1 < segm2 + segm3 and segm2 < segm1 + segm3 and segm3 < segm1 + segm2:
    if segm1 == segm2 == segm3:
        triangulo = "equilátero"
    elif segm1 == segm2 or segm1 == segm3 or segm2 == segm3:
        triangulo = "isósceles"
    else:
        triangulo = "escaleno"

    print(f"Os segmentos acima podem formar um triângulo {triangulo}.")
else:
    print("Os segmentos acima não podem formar um triângulo.")
