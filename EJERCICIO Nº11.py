numero = int(input("Introduce un número: "))
primo = True

if numero <= 1:
    primo = False
else:
    for i in range(2, numero):
        if numero % i == 0:
            primo = False

if primo:
    print("Es primo")
else:
    print("No es primo")