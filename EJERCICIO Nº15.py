pago = 10
total = 0

for mes in range(1, 21):
    print("Mes", mes, ":", pago, "€")

    total = total + pago
    pago = pago * 2

print("Total pagado:", total, "€")