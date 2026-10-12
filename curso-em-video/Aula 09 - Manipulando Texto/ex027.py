# Primeiro e último nome de uma pessoa

nome = input("Digite seu nome completo: ").strip().split()

print(
    f"Muito prazer em te conhecer!",
    f"Seu primeiro nome é {nome[0]}",
    f"Seu último nome é {nome[-1]}",
    sep="\n"
)
