# Analisador de Textos

nome = input("Digite o seu nome completo: ").strip()

print(
    f"Seu nome em maiúsculas é {nome.upper()}",
    f"Seu nome em minúsculas é {nome.lower()}",
    f"Seu nome tem, ao todo, {len(nome.replace(' ', ''))} letras",
    f"Seu primeiro nome tem {len(nome.split()[0])} letras",
    sep="\n"
)
