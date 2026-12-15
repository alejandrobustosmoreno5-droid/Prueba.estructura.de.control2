trabajadores = int(input("Número de trabajadores: "))
precio_hora = float(input("Precio por hora: "))

total_empresa = 0

for i in range(1, trabajadores + 1):
    dias = int(input("Días trabajados: "))
    total_horas = 0

    for dia in range(1, dias + 1):
        horas = float(input("Horas del día " + str(dia) + ": "))
        total_horas = total_horas + horas

    sueldo = total_horas * precio_hora

    print("Sueldo del trabajador", i, ":", sueldo, "€")

    total_empresa = total_empresa + sueldo

print("Total pagado por la empresa:", total_empresa, "€")