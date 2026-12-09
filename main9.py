from abc import ABC, abstractmethod

class forma_geometrica(ABC):

    @abstractmethod
    def calcular_area(self):
        pass

class quadrado(forma_geometrica):
    def calcular_area(self):
        a = float(input("digite o número para o calculo de area do quadrado: "))
        return print(a**2)

class retangulo(forma_geometrica):
    def calcular_area(self):
        a = float(input("Digite o primeiro numero para calcular a area do retangulo: "))
        b = float(input("Agora o segundo: "))
        return print(a * b)

class circulo(forma_geometrica):
    def calcular_area(self):
        r = float(input("digite seu raio para calcular a area do circulo:"))
        return print(3.14 * r ** 2)

caixa = quadrado()
paralelepipedo = retangulo()
bola = circulo()

caixa.calcular_area()
paralelepipedo.calcular_area()
bola.calcular_area()