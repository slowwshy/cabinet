from abc import ABC, abstractmethod

class notificacao(ABC):

    @abstractmethod
    def envio(self):
        pass

class notificacaoSMS(notificacao):
    def envio(self):
        return print("voce recebeu um sms")

class notificacaoEmail(notificacao):
    def envio(self):
        return print("voce recebeu um Email")

class notificacaoPush(notificacao):
    def envio(self):
        return print("voce recebeu um commit")

sms = notificacaoSMS()
email = notificacaoEmail()
commit = notificacaoPush()

sms.envio()
email.envio()
commit.envio()