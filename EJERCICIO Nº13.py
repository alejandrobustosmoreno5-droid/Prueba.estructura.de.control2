total_horas = 0

precio_hora = float(input("Precio por hora: "))

for dia in range(1, 7):
    horas = float(input("Horas del día " + str(dia) + ": "))
    total_horas = total_horas + horas

sueldo = total_horas * precio_hora

print("Total de horas:", total_horas)
print("Sueldo semanal:", sueldo, "€")