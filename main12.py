from abc import ABC, abstractmethod

class transporte(ABC):

    def __init__(self, quantidade_de_passageiros):
        self.__quantidade_de_passageiros = quantidade_de_passageiros
        
    @property
    def quantidade_de_passageiros(self):
        return self.__quantidade_de_passageiros


    @abstractmethod
    def calcular_tarifa(self):
        pass

    @abstractmethod
    def iniciar_viagem(self):
        pass

class Onibus(transporte):
    def calcular_tarifa(self):
        base = 3.80
        por_km = 1.50
        distancia = 30
        return print(base + (por_km * distancia))

    def iniciar_viagem(self):
        return self.quantidade_de_passageiros
    


class Taxi(transporte):
    def calcular_tarifa(self):
        base = 6.50
        por_km = 6.43
        distancia = 50
        return print(base + (por_km * distancia))

    def iniciar_viagem(self):
        return self.quantidade_de_passageiros

class Metro(transporte):
    def calcular_tarifa(self):
            base = 7.0
            por_km = 3.50
            distancia = 80
            return print(base + (por_km * distancia))
    
    def iniciar_viagem(self):
        return self.quantidade_de_passageiros

onibus = Onibus(40)
onibus.calcular_tarifa()
print(onibus.iniciar_viagem())

taxi = Taxi(4)
taxi.calcular_tarifa()
print(taxi.iniciar_viagem())

metro = Metro(100)
metro.calcular_tarifa()
print(metro.iniciar_viagem())


