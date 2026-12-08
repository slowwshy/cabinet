class conta_bancaria:
    def __init__(self, cliente, saldo):
        self.__saldo = saldo
        self.cliente = cliente
        
    def depositar(self, deposito):
        self.__saldo += deposito

    def saque(self, saque):
        if saque > self.__saldo:
            print("você não tem saldo")
        else:
            self.__saldo -= saque

    def Seu_saldo(self):
        return self.__saldo

Pessoa = conta_bancaria("jão", 4000)

Pessoa.depositar(500)
Pessoa.saque(2000)

print(Pessoa.Seu_saldo())