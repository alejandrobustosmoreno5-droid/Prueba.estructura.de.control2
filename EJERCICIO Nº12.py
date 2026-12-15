total = 0

for mes in range(1, 13):
    cantidad = float(input("Dinero ahorrado en el mes: "))

    total = total + cantidad

    print("Llevas ahorrados:", total, "€")

print("Ahorro total del año:", total, "€")