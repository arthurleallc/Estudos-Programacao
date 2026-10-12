# Verificando as primeiras letras de um texto

cidade = input("Em que cidade você nasceu? ").strip()

print(
    "Sua cidade começa com \"Santo\"?",
    cidade.lower().split()[0] == "santo"
)

