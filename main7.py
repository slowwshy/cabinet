from abc import ABC, abstractmethod

class pagamento(ABC):

    @abstractmethod
    def processar_pagamento(self):
        pass


class pagamento_pix(pagamento):
    def processar_pagamento(self):
        return print("transação com pix feita")

class pagamento_cartao(pagamento):
     def processar_pagamento(self):
        return print("transação com cartão feita")



celular = pagamento_pix()
cartao = pagamento_cartao()

celular.processar_pagamento()
cartao.processar_pagamento()