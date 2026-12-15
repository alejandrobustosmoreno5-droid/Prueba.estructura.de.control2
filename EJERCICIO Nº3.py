suma = 0
contador = 0

numero = float(input("Introduce un número (0 para terminar): "))

while numero != 0:
    suma = suma + numero
    contador = contador + 1

    numero = float(input("Introduce otro número: "))

    print("Suma:", suma)
    media = suma / contador
    if contador > 0:

    print("Media:", media)
else:
    print("No se han introducido números")