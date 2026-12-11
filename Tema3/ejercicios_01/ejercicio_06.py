def filtrar_calorias(lista_comidas, max_calorias): 
    lista = [
        (nombre, calorias)
        for nombre, calorias in lista_comidas
            if calorias <= max_calorias
    ]
    return lista

comidas = [("Ensalada", 250), ("Pizza", 800), ("Manzana", 9)]
print(filtrar_calorias(comidas, 250))
print(filtrar_calorias([],250))