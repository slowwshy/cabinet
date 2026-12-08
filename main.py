class PessoA:
    def __init__(self, nome, idade):
        self.nome = nome
        self.__idade = idade
        pass

    def SuaIdade(self):
        return self.__idade

    def mudarIdade(self, nova_idade):
        if nova_idade > 0:
            self.__idade = nova_idade
        else:
            print("tu n tem essa idade")


pessoa = PessoA("Carlos", 7)

pessoa.mudarIdade(69)

print(pessoa.SuaIdade())