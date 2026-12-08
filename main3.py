class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.__preco = preco
        self.__quantidade = quantidade

    def adicionar_estoque(self, unidades):
        if unidades > 0:
            self.__quantidade += unidades
        else:
            print("A quantidade deve ser positiva.")

    def remover_estoque(self, unidades):
        if unidades <= 0:
            print("A quantidade deve ser positiva.")
        elif unidades > self.__quantidade:
            print("Estoque insuficiente.")
        else:
            self.__quantidade -= unidades

    def exibir_dados(self):
        print(f"Produto: {self.nome}")
        print(f"Preço: R$ {self.__preco:.2f}")
        print(f"Quantidade: {self.__quantidade}")


produto1 = Produto("Teclado", 150, 10)

produto1.adicionar_estoque(5)
produto1.remover_estoque(3)
produto1.exibir_dados()