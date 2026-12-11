def generar_estrellas(numero):

    for i in range(0, numero):
        print('*' * numero)

    for i in range(0, numero):
        print('' * (numero * 2) + '*' * numero)

numero = int(input("Diga el número:\n"))

generar_estrellas(numero)