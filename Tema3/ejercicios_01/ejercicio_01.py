#Escriba un programa que pida un número. Después pregunte cuántos números se van a introducir, pida
#esos números, y escriba cuántos de esos números era mayor que el anterior.

anterior = float(input("Diga un número: "))
cantidad = int(input("¿Cúantos números va a introducir?: "))
mayores = 0
for i in range(cantidad):
    num = int(input("Escribe un número"))
    if num > anterior:
        mayores += 1
    anterior = num
print("Has escrito", mayores, "números que el anterior")
