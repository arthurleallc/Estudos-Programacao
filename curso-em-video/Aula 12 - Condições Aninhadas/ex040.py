# Aquele clássico da Média

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2

if media < 5:
    result = "foi reprovado."
elif media < 7:
    result = "está em recuperação."
else:
    result = "foi aprovado."

print(f"Tirando {nota1} e {nota2}, a média do aluno é {media:.1f}.\n"
      f"O aluno {result}")
