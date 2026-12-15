trabajadores = int(input("Número de trabajadores: "))
precio_hora = float(input("Precio por hora: "))

total_empresa = 0

for i in range(1, trabajadores + 1):
    horas = float(input("Horas trabajadas: "))

    sueldo = horas * precio_hora

    print("Sueldo del trabajador", i, ":", sueldo, "€")

    total_empresa = total_empresa + sueldo

print("Total pagado por la empresa:", total_empresa, "€")