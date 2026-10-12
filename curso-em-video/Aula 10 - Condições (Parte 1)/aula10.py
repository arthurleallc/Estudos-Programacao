nome = input("Qual é seu nome: ")

if nome == "Arthur":
    print("Que nome lindo você tem!")
else:
    print("Seu nome é tão normal!")
print(f"Bom dia, {nome}!")

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2

print(f"A sua média foi {media:.1f}")

if media >= 6.0:
    print("Sua média foi boa! PARABÉNS!")
else:
    print("Sua média foi ruim! ESTUDE MAIS!")

#print("PARABÉNS!" if media >= 6 else "ESTUDE MAIS!")