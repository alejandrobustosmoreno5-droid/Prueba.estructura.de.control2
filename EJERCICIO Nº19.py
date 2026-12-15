opcion = 0

while opcion != 4:
    print("1. Saludar")
    print("2. Sumar")
    print("3. Despedirse")
    print("4. Salir")

    opcion = int(input("Elige una opción: "))

    if opcion == 1:
        print("Hola")
    elif opcion == 2:
        numero1 = int(input("Primer número: "))
        numero2 = int(input("Segundo número: "))
        print("Resultado:", numero1 + numero2)
    elif opcion == 3:
        print("Adiós")
    elif opcion == 4:
        print("Saliendo del programa")
    else:
        print("Opción incorrecta")