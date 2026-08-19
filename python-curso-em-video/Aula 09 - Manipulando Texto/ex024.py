#Verificando as primeiras letras de um texto

c=input("Em que cidade você nasceu? ")
print("Sua cidade começa com \"Santo\"?","santo" in (c.lower().split()[0]))
