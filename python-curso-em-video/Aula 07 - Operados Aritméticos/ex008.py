#Conversor de medidas

m=float(input("Qual a medida em metros? "))
#print(f"{m} é o mesmo valor que {m*100} centímetros e {m*1000} milímetros")
print(f"{m/1000}Km\n{m/100}Hm\n{m/10}Dam\n{m*10:.0f}Dm\n{m*100:.0f}Cm\n{m*1000:.0f}Mm")
