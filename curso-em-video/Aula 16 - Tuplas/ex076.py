# Lista de Preços com Tupla

listagem = ("Lápis", 1, "Borracha", 1, "Caderno", 15.90, "Estojo", 25.00, "Transferidor",
            4.50, "Compasso", 9.99, "Mochila", 125.00, "Canetas", 5.00, "Livro", 34.90)

print("-"*40)
print("LISTAGEM DE PREÇOS".center(40))
print("-"*40)

for i in range(0, len(listagem), 2):
    print(listagem[i].ljust(30, ".") + "R$ " + f"{listagem[i + 1]:.2f}".rjust(6))

print("-"*40)
