# Dissecando uma variável

a = input("Digite algo: ")

print(f"O tipo primitivo desse valor é: {type(a)}")
print(f"Esse valor só tem espaços?? {a.isspace()}")
print(f"Esse valor é número?? {a.isnumeric()}")
print(f"Esse valor é alfabético?? {a.isalpha()}")
print(f"Esse valor é alfanumérico?? {a.isalnum()}")
print(f"Esse valor está em maiúsculas?? {a.isupper()}")
print(f"Esse valor está em minúsculas?? {a.islower()}")
print(f"Esse valor tem iniciais maiúsculas?? {a.istitle()}")
