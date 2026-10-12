# Validação de Dados

s = input("Digite seu sexo (M/F): ").upper().strip()[0]
while s != "M" and s != "F":
    s = input("Sexo inválido, digite novamente: ").upper().strip()[0]
print(f"Sexo {s} registrado.")
