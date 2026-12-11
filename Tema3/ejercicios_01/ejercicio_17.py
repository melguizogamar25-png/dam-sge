def normalizar_usuario(nombre):
    nombre = nombre.strip()
    nombre = nombre.replace(" ", "_")
    nombre = nombre.lower()
    return nombre

print(normalizar_usuario("Marta Melguizo García"))