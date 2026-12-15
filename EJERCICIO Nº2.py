#Este permite generar numeros aleatorios y genera un numero del 1 al 100
#empieza en 0 intentos y se van sumando cada vez que fallas
#Y despues comprueba si hemos acertado el numero y cuando se caban los intentos te revela el numero
import random

secreto = random.randint(1, 100)
intentos = 0
acertado = False

while intentos < 10 and acertado == False:
    numero = int(input("Adivina el número: "))
    intentos = intentos + 1

    if numero == secreto:
        print("¡Correcto! Lo has acertado en", intentos, "intentos")
        acertado = True
    elif numero < secreto:
        print("El número es mayor")
        print("Te quedan", 10 - intentos, "intentos")
    else:
        print("El número es menor")
        print("Te quedan", 10 - intentos, "intentos")

if acertado == False:
    print("Has agotado los intentos. El número era:", secreto)