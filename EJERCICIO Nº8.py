inferior = int(input("Límite inferior: "))
superior = int(input("Límite superior: "))

while inferior > superior:
    print("Error: el límite inferior es mayor")
    inferior = int(input("Límite inferior: "))
    superior = int(input("Límite superior: "))

suma = 0
fuera = 0
limites = False

numero = int(input("Introduce un número (0 para terminar): "))

while numero != 0:
    if numero > inferior and numero < superior:
        suma = suma + numero
    elif numero == inferior or numero == superior:
        limites = True
    else:
        fuera = fuera + 1

    numero = int(input("Introduce otro número: "))

print("Suma dentro del intervalo:", suma)
print("Números fuera del intervalo:", fuera)

if limites:
    print("Se ha introducido algún número igual a los límites")
else:
    print("No se han introducido números iguales a los límites")