#Analisador de Textos

n=input("Digite o seu nome completo: ")
print(
    f"Seu nome em maiúsculas é {n.upper().strip()}",
    f"Seu nome em minúsculas é {n.lower().strip()}",
    f"Seu nome tem, ao todo {len(n.replace(' ', ''))} letras",
    f"Seu primeiro nome tem {len(n.split()[0])} letras",
    sep="\n"
)