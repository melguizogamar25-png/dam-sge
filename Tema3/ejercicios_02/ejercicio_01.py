def aplicar_descuento(precio, descuento):
    return precio - (precio * descuento / 100)

def aplicar_iva(precio, porcentaje_iva):
    return precio + (precio * porcentaje_iva / 100)

def calcular_cesta(cesta, funcion):
    total = 0
    for precio, porcentaje in cesta.items():
        total += funcion(precio, porcentaje)
    return total

cesta_compra = {100: 10, 50: 21, 200: 5, 30: 15, 80: 4}
print("Total con descuentos:", calcular_cesta(cesta_compra, aplicar_descuento))
print("Total con IVA:", calcular_cesta(cesta_compra, aplicar_iva))