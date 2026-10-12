# Primeira e última ocorrência de uma string

frase = input("Digite uma frase: ").lower().strip()

print(
    f"A letra \"A\" aparece {frase.count("a")} vezes na frase",
    f"A primeira letra \"A\" apareceu na posição {frase.find("a") + 1}",
    f"A última letra \"A\" apareceu na posição {frase.rfind("a") + 1}",
    sep="\n"
)
