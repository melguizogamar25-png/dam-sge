import random

def tirar_dado():
    return random.randint(1, 6)

def simular_tiradas(n):
    return [tirar_dado() for _ in range(n)]

def contar_apariciones(tiradas, numero):
    return tiradas.count(numero)

def probabilidad_estimada(tiradas, numero, futuras_tiradas=100):
    if not tiradas:
        return 0
    frecuencia = contar_apariciones(tiradas, numero) / len(tiradas)
    return round(frecuencia * futuras_tiradas, 2)

num_tiradas = int(input("¿Cuántas veces quieres tirar el dado?: "))
cara = int(input("¿Qué número del dado (1-6) quieres analizar?: "))

historial = simular_tiradas(num_tiradas)
veces = contar_apariciones(historial, cara)
estimacion = probabilidad_estimada(historial, cara, 100)

print("Historial de tiradas:", historial)
print(f"El {cara} ha salido {veces} veces.")
print(f"En 100 tiradas saldría aproximadamente {estimacion} veces.")