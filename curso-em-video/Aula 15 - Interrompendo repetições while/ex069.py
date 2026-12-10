# Análise de dados do grupo

total18 = homem = mulher20 = 0

print("CADASTRE UMA PESSOA")

while True:
    idade = int(input("Idade: "))
    sexo = input("Sexo: (M/F) ").strip().upper()[0]

    while sexo not in "MF":
        sexo = input("Dados inválidos! Sexo: (M/F) ").strip().upper()[0]
    if idade >= 18:
        total18 += 1

    if sexo == "M":
        homem += 1

    if idade < 20 and sexo == "F":
        mulher20 += 1

    sn = input("Quer continuar? (S/N) ").upper()

    while sn not in "SN":
        sn = input("Resposta inválida! Quer continuar? (S/N) ").upper()

    if sn == "N":
        break

print(f"Total de pessoas com mais de 18 anos: {total18}",
      f"Ao todo temos {homem} homens cadastrados",
      f"E temos {mulher20} mulheres com menos de 20 anos",
      sep="\n"
      )
