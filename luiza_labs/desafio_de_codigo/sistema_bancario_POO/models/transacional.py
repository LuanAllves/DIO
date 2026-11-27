from abc import ABC, abstractmethod
from datetime import datetime


class Historico():
    def __init__(self, transacao):
        self._transacoes = []

    @property
    def transacao(self):
        return self._transacoes
    
    def adicionar_transacao(self, transacao):
        self._transacao.append(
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
        self.data = datetime.now().strftime("%d-%m-%Y %H:%M:%s")
        self.tipo = Deposito.__name__


class Saque(Transacao):
    def __init__(self, valor, conta):
        self.valor = valor
        self.conta = conta
        self.data = datetime.now().strftime("%d-%m-%Y %H:%M:%s")
        self.tipo = Saque.__name__