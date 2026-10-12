# Analisador completo

soma = media = maioridade = 0
nomevelho = ""
mulher20 = 0

for p in range(1, 5):
    print(f"{p}° Pessoa")

    nome = input("Nome: ").strip()
    idade = int(input("Idade: "))
    sexo = input("Sexo (M/F): ").strip()

    soma += idade

    if sexo in "Mm" and idade > maioridade:
        maioridade = idade
        nomevelho = nome

    if sexo in "Ff" and idade < 20:
        mulher20 += 1

media = soma / 4

print(f"A média de idade do grupo é: {media} anos.\n"
      f"O homem mais velho é {nomevelho} e tem {maioridade} anos.\n"
      f"Ao todo são {mulher20} mulheres com menos de 20 anos.")
