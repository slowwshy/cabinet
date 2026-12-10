class Produto:
    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.__preco = preco
        self.__estoque = estoque

    @property
    def preco(self):
        return self.__preco

    @property
    def estoque(self):
        return self.__estoque


p = Produto("Teclado", 150.0, 10)
print(p.preco)    
print(p.estoque)  