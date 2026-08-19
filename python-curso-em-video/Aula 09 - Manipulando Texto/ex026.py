#Primeira e última ocorrência de uma string

f=str(input("Digite uma frase: ").lower().strip())
print(
    f"A letra \"A\" aparece {f.count("a")} vezes na frase",
    f"A primeira letra \"A\" apareceu na posição {f.find("a")+1}",
    f"A última letra \"A\" apareceu na posição {f.rfind("a")+1}",
    sep="\n"
)
