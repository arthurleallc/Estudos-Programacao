for c in range (0, 6):
    print(c)
print("Forma Crescente")
print()

for c in range (6, 0, -1):
    print(c)
print("Forma Decrescente")
print()

for c in range (0, 6, 2):
    print(c)
print("Pulando de 2 em 2")
print()

inicio = int(input("Início: "))
fim = int(input("Fim: "))
passo = int(input("Passo: "))
for c in range (inicio, fim + 1, passo):
    print(c)
print("FIM")
print()

soma = 0
for c in range (0, 3):
    numero = int(input("Digite um valor: "))
    soma = soma + numero
print(f"O somatório de todos os valores foi {soma}.")
