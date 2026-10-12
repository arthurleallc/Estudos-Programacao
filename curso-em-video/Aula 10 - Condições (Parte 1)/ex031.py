# Custo da Viagem

distancia = float(input("Qual é a distância da viagem? "))

print(f"Você está prestes a começar uma viagem de {distancia} Km.")

if distancia <= 200:
    preco = distancia * 0.50
else:
    preco = distancia * 0.45

print(f"E o preço da sua passagem será R${preco:.2f}")
