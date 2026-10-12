# Sequência de Fibonacci v1.0

a = 0
b = 1
contador = 0
termos = int(input("Digite quantos termos você quer mostrar: "))

while contador < termos:
    print(f"{a}", end=" → ")

    proximo = a + b
    a = b
    b = proximo

    contador += 1
print("FIM")
