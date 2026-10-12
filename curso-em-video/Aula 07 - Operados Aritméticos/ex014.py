# Conversor de Temperaturas

temperatura = float(input("Informe a temperatura em ºC: "))

fahrenheit = (temperatura * 9 / 5) + 32
kelvin = temperatura + 273.15

print(f"{temperatura:.1f}ºC, corresponde a {fahrenheit:.1f}ºF e {kelvin:.1f}K")
