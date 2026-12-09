from abc import ABC, abstractmethod

class funcionario(ABC):
    def __init__(self, nome, matricula):
        self.matricula = matricula
        self.nome = nome

    @abstractmethod
    def calcular_salario(self):
        pass

class funcionario_clt(funcionario):
    def calcular_salario(self):
        return print(f"{self.nome}, da matricula {self.matricula}, 2000 de salario")

class funcionario_pj(funcionario):
    def calcular_salario(self):
        return print(f"{self.nome}, da matricula {self.matricula}, 3000 de salario")

Pj = funcionario_pj("carlos", 298371274)
Clt = funcionario_clt("jão", 214255155)

Pj.calcular_salario()
Clt.calcular_salario()
