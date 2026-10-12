# Procurando uma string dentro de outra

nome = input("Qual seu nome completo? ")

print("Seu nome tem Silva?", "silva" in (nome.lower().split()))
