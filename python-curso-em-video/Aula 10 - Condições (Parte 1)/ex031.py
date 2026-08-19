#Custo da Viagem

d=float(input("Qual é a distância da viagem? "))
print(f"Você está prestes a começar uma viagem de {d}Km.")
if d <= 200:
    print(f"E o preço da sua passagem será R${d*0.5:.2f}")
else:
    print(f"E o preço da sua passagem será R${d*0.45:.2f}")

#print(f"E o preço da sua passagem será R${d*0.5 if d <= 200 else d*0.45:.2f}")
