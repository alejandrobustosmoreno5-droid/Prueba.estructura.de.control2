#Lo que hace es pedir un numero que empiece en 1 y repite desde el uno al numero que introduce y ya multiplica el numero por el actual
numero = int(input("Introduce un número: "))
factorial = 1

for i in range(1, numero + 1):
    factorial = factorial * i

print("El factorial es:", factorial)