from abc import ABC, abstractmethod

class Veiculo(ABC):
    def ligar(self):
        print("Veículo ligado")

    def desligar(self):
        print("Veículo desligado")

    @abstractmethod
    def mover(self):
        pass


class Carro(Veiculo):
    def mover(self):
        print("O carro está andando sobre quatro rodas")


class Moto(Veiculo):
    def mover(self):
        print("A moto está andando sobre duas rodas")


carro = Carro()
carro.ligar()
carro.mover()
carro.desligar()

moto = Moto()
moto.ligar()
moto.mover()
moto.desligar()