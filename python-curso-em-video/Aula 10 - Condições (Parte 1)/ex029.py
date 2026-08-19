#Radar eletrônico

v=float(input("Qual a velocidade atual do carro? "))
if v>80:
    print("MULTADO! Você excedeu o limite permitido que é de 80Km/h",
          f"Você deve pagar uma multa de R${(v-80)*7:.2f}",
    sep="\n")
print("Tenha um bom dia! Diriga com segurança!")
