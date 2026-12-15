cantidad = int(input("¿Cuántos números primos quieres mostrar? "))

numero = 2
contador = 0

while contador < cantidad:
    primo = True

    for i in range(2, numero):
        if numero % i == 0:
            primo = False

    if primo:
        print(numero)
        contador = contador + 1

    numero = numero + 1