porcentaje = int(input("¿Cúal es el porcentaje de batería de tu móvil?: "))

def estado_bateria(porcentaje):
    if 80 <= porcentaje <= 100:
        return "Perfecto"
    elif 30 <= porcentaje <= 79:
        return "Aceptable"
    elif 10 <= porcentaje <= 29:
        return "Modo ahorro"
    else: 
        return "Coge ya un enchufe"