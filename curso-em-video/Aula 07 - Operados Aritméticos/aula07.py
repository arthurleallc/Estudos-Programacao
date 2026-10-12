numero1 = int(input("Digite um valor: "))
numero2 = int(input("Digite outro valor: "))

soma = numero1 + numero2
subtracao = numero1 - numero2
multiplicacao = numero1 * numero2
divisao = numero1 / numero2
potencia = numero1 ** numero2
divisao_inteira = numero1 // numero2
resto = numero1 % numero2

print(f"A adição entre {numero1} e {numero2} vale {soma}")
print(f"A subtração entre {numero1} e {numero2} vale {subtracao}")
print(f"A multiplicação entre {numero1} e {numero2} vale {multiplicacao}")
print(f"A divisão entre {numero1} e {numero2} vale {divisao}")
print(f"A potência entre {numero1} e {numero2} vale {potencia}")
print(f"A divisão inteira entre {numero1} e {numero2} vale {divisao_inteira}")
print(f"O resto da divisão (módulo) entre {numero1} e {numero2} vale {resto}")