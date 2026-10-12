# Detector de Palíndromo

frase = input("Digite uma frase: ").upper().replace(" ","")
fraseinv = frase[::-1]

print(f"A frase {frase} ao contrário fica: {fraseinv}")

if frase == fraseinv:
    print("A frase é um palíndromo.")
else:
    print("A frase não é um palíndromo.")


"""
frase = input("Digite uma frase: ").upper().replace(" ", "")
fraseinv = ""

for c in frase:
    fraseinv = c + fraseinv

print(f"A frase {frase} ao contrário fica: {fraseinv}")

if frase == fraseinv:
    print("A frase é um palíndromo")
else:
    print("A frase não é um palíndromo")
"""
