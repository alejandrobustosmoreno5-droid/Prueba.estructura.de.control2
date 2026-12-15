#indica cuántos números vamos a introducir.Los tres contadores empiezan en cero.
#repite tantas veces como números hayamos indicado.
cantidad = int(input("¿Cuántos números quieres introducir? "))

positivos = 0
negativos = 0
ceros = 0

for i in range(cantidad):
    numero = float(input("Introduce un número: "))

    if numero > 0:
        positivos = positivos + 1
    elif numero < 0:
        negativos = negativos + 1
    else:
        ceros = ceros + 1

print("Positivos:", positivos)
print("Negativos:", negativos)
print("Ceros:", ceros)