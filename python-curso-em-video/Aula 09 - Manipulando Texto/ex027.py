#Primeiro e último nome de uma pessoa

n=input("Digite seu nome completo: ").strip().split()
print(
    f"Muito prazer em te conhecer!",
    f"Seu primeiro nome é {n[0]}",
    f"Seu último nome é {n[-1]}",
    sep="\n"
)
