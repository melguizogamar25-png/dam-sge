def total_compra(lista_productos, iva=21):
    if not lista_productos:
        return 0
    return sum(lista_productos) * (1 + iva / 100)