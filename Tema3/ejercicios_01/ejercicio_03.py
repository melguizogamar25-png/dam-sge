def comprobar_creciente():
    cantidad = int(input("¿Cúantos números va a introducir?: "))
    if cantidad > 0:
        anterior = float(input("Escriba un número: "))
        for i in range(cantidad -1):
            num = float(input("Escriba un número: "))
            if num <= anterior:
                print(f"{num} no es mayor que {anterior}")
            anterior = num

comprobar_creciente()
    