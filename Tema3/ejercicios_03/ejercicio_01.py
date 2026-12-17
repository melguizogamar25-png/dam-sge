class Yogur:

    calorias = 120.5

    def __init__(self, sabor, marca, tamaño, trocitos = False, ):
        self.sabor = sabor
        self.marca = marca
        self.tamaño = tamaño
        self.trocitos = trocitos

    def contar_calorias(self):
        return self.calorias * self.tamaño / 100
        

class Desnatado(Yogur):

    def __init__(self, porcentaje, sabor, marca, tamaño, trocitos=False):
        super().__init__(sabor, marca, tamaño, trocitos)
        self.porcentaje = porcentaje

    def contar_calorias(self):
        return super().contar_calorias() * (1 - self.porcentaje / 100)


class Proteinas(Yogur):

    def __init__(self,proteico, sabor, marca, tamaño, trocitos=False):
        super().__init__(sabor, marca, tamaño, trocitos)
        self.proteico = proteico

    def contar_calorias(self):
        return super().contar_calorias() + self.proteico

class ContarCalorias: 
    
    def contar(self, yogur):
        return contar