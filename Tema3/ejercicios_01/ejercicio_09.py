def mas_procastina(diccionario_horas):
    if not diccionario_horas:
        return None
    return max(diccionario_horas, key=diccionario_horas.get)
