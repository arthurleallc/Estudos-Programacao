# Conversor de Bases Numéricas

numero = int(input("Digite um número inteiro: "))

conversao = int(input(
    "Qual a base de conversão?\n"
    "1 - Binário\n"
    "2 - Octal\n"
    "3 - hexadecimal\n"
    "Escolha: "
))

if conversao == 1:
    resultado = bin(numero)[2:]
    base = "binário"
elif conversao == 2:
    resultado = oct(numero)[2:]
    base = "octal"
elif conversao == 3:
    resultado = hex(numero)[2:]
    base = "hexadecimal"
else:
    print("Opção inválida!")
    resultado = None
    base = None

if resultado is not None:
    print(f"{numero} convertido para {base} é igual a {resultado}.")