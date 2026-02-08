# Funcion calcula el impuesto a pagar
def calcular_total_pago(pago_sin_impuesto, impuesto):
    pago_total = pago_sin_impuesto + pago_sin_impuesto * (impuesto/100)
    return pago_total

# Funcion
pago_sin_impuesto = float(input("Ingrese el pago sin impuesto: "))
impuesto = float(input("Ingrese el porcentaje de impuesto: "))
total_pago = calcular_total_pago(pago_sin_impuesto, impuesto)
print(f"El total a pagar con impuesto es: {total_pago:.2f}")                               