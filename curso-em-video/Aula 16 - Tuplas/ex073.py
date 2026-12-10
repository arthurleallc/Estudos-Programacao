# Tuplas com Times de Futebol

brasileirao = ("Flamengo", "Palmeiras", "Cruzeiro", "Fluminense", "Athletico-PR", "Bahia",
               "Atlético-MG", "RB Bragantino", "Santos", "São Paulo", "Botafogo", "Coritiba", "Vasco",
               "Mirassol", "Vitória", "Internacional", "Corinthians", "Grêmio", "Remo", "Chapecoense")

print(f"Os 5 primeros colocados são: {brasileirao[:5]}")
print(f"Os 4 últimos colocados são: {brasileirao[-4:]}")
print(f"Time em ordem alfabética: {sorted(brasileirao)}")
print(f"A Chapecoense está na {brasileirao.index("Chapecoense") + 1}° posição")
