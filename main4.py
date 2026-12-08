class funcionario:
    def __init__(self, salario):
        self.__salario = salario

    def consultar_salario(self):
        if self.__salario < 0:
            print("salario negativo não é permitido")
        else:
            return self.__salario
    def aumentar_salario(self):
        self.__salario += self.__salario / 10
        return self.__salario

Gerente = funcionario(1000)

print(Gerente.consultar_salario())
print(Gerente.aumentar_salario())