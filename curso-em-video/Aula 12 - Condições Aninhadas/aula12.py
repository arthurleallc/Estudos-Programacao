nome = input("Qual é seu nome? ")

if nome == "Arthur":
    print("Que nome bonito!")
elif nome == "Gustavo" or nome == "Fernanda":
    print("Seu nome é popular no Brasil!")
elif nome == "Maria" or nome == "Ana" or nome == "José" or nome == "João":
    print("Seu nome é bíblico!")
else:
    print("Seu nome é bem legal!")

print(f"Tenha um bom dia {nome}!")
