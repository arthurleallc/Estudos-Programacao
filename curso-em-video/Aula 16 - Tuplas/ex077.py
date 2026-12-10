# Contando vogais em Tupla

palavras = ("aprender", "programar", "linguagem", "python", "curso", "gratis", "estudar",
            "praticar", "trabalhar", "mercado", "programador", "futuro")

for p in palavras:
    vogais = ""

    for letra in p:
        if letra in "aeiou":
            vogais += letra + " "

    print(f"Na palavra {p.upper()} temos {vogais}")
