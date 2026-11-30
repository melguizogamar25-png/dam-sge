#Hacer una pregunta tipo test con 4 respuestas posibles indicando cual es la verdadera
#Desde la página 219 - 224

#Definir una función
def say_hello():
    print('Hola!!')

#LLamar a una función
say_hello()

#Devolver un valor
def one():
    return 1

#Vamos ha hacer 3 funciones
#Una función que se le pase parametros básicos, haga algo y devuelva algo

def multiplica(valor1, valor2):
    return valor1 * valor2

print(multiplica(3,4))

#Una función que se le pasen parametros, haga algo y no devuelva nada

def saludo_personalizado(nombre):
    print(f'Hola {nombre}')

saludo_personalizado('Marta')

#Una función a la que no se le pase nada, haga algo y devuelva algo

