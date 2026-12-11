texto = "este es el texto que sigue"

def modo_avion(texto, activar=True):
    if activar:
        return f"MODO AVIÓN {texto}"
    return texto