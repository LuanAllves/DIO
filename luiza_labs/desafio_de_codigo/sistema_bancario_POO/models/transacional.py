from abc import ABC, ABCMeta, abstractmethod
from datetime import datetime


class Historico():
    def __init__(self):
        self._transacoes = []

    @property
    def transacao(self):
        return self._transacoes
    
    def adicionar_transacao(self, transacao):
        self._transacoes.append(
            {
                "tipo": transacao.tipo,
                "valor": transacao.valor,
                "data": transacao.data,
                "conta": transacao.conta
            }
        )


class Transacao(ABC):
    @abstractmethod
    def registrar(conta):
        pass


class Deposito(Transacao):
    def __init__(self, valor, conta):
        self.valor = valor
        self.conta = conta
        self.data = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.tipo = Deposito.__name__

    def registrar(self, conta):
        conta.historico.adicionar_transacao(self)


class Saque(Transacao):
    def __init__(self, valor, conta):
        self.valor = valor
        self.conta = conta
        self.data = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.tipo = Saque.__name__

    def registrar(self, conta):
        conta.historico.adicionar_transacao(self)