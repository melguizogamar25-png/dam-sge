class Yogur:

    def __init__(self, sabor, marca, tamaño, trocitos = False, ):
        self.sabor = sabor
        self.marca = marca
        self.tamaño = tamaño
        self.trocitos = trocitos

    def contar_calorias():
        

class Desnatado(Yogur):

    def __init__(self, porcentaje, sabor, marca, tamaño, trocitos=False):
        super().__init__(sabor, marca, tamaño, trocitos)
        self.porcentaje = porcentaje

        