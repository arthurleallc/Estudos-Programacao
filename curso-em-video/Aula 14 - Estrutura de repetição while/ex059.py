# Criando um Menu de Opções

n1 = int(input("Digite o primeiro valor: "))
n2 = int(input("Digite o segundo valor: "))

esc = int(input("""
1 - somar
2 - multiplicar
3 - maior
4 - novos números
5 - finalizar programa
Digite sua opção: """))

while esc != 5:
    if esc == 1:
        print(f">>>A soma de {n1} + {n2} é {n1 + n2}.")

    elif esc == 2:
        print(f">>>A multiplicação de {n1} x {n2} é {n1 * n2}.")

    elif esc == 3:
        maior = n1
        if n2 > maior:
            maior = n2
        print(f">>>O maior valor entre {n1} e {n2} é {maior}.")

    elif esc == 4:
        print("Digite novamente.")
        n1 = int(input("Primeiro valor: "))
        n2 = int(input("Segundo valor: "))

    elif esc < 1 or esc > 5:
        print(">>>Opção inválida. Tente novamente.")

    esc = int(input("""
1 - somar
2 - multiplicar
3 - maior
4 - novos números
5 - finalizar programa
Digite sua opção: """))

print("FIM DO PROGRAMA!")
