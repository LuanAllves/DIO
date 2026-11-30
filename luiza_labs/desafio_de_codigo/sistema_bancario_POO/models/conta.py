import math
import random
from .transacional import Historico, Saque, Deposito


class Conta:
    contas_existentes = set()

    # Construtor
    def __init__(self, cliente, numero):
        self._cliente = cliente
        self._historico = Historico()
        self._numero = numero
        self._saldo = 0
        self._agencia = "0001"

    @property
    def saldo(self):
        return f"Saldo atual: R$ {self._saldo:.2f}"

    @property
    def numero(self):
        return self._numero
    
    @property
    def historico(self):
        return self._historico
    
    @property
    def agencia(self):
        return self._agencia
    
    @property
    def cliente(self):
        return self._cliente
    

    # Metodo de Saque
    def sacar(self, valor, conta):
        if not math.isfinite(valor):
            print("[Error]: Informe um valor finito para o saque.")
            return False

        if valor <= 0:
            print("[Error]: Não foi possivel efetuar o saque. Informe um valor maior que R$ 0,00")
            return False

        if valor > self._saldo:
            print("[Error]: Saldo insuficiente!")
            return False

        try:
            self._saldo -= valor
            print("[OK]: Saque efetuado com sucesso!")
            new_saque = Saque(valor, conta)
            new_saque.registrar(conta)
            return True
        except Exception as e:
            print("[Error]: Não possivel efetuar o saque. Erro desconhecido!")
            return False
        
    # Metodo de Deposito
    def depositar(self, valor, conta):
        if not math.isfinite(valor):
            print("[Error]: Informe um valor finito para o deposito.")
            return False

        if valor <= 0:
            print("Não foi possivel efetuar o deposito. Informe um valor maior que R$ 0,00")
            return False

        try:
            self._saldo += valor
            print("[OK]: Deposito efetuado com sucesso!")
            new_deposito = Deposito(valor, conta)
            new_deposito.registrar(conta)
            return True
        except Exception as e:
            print("[Error]: Não possivel efetuar o deposito. Erro desconhecido!")
            return False

    # Metodo estatico para gerar numero da conta
    @staticmethod
    def gerar_numero_conta():
        numero_conta = f"{random.randint(0, 99999):05d}"
        dv = random.randint(0, 9)

        return f"{numero_conta}-{dv}"

    # ClassMethod para criar novas contas
    @classmethod
    def nova_conta(cls, cliente):
        while True:
            numero_conta = cls.gerar_numero_conta() # Gera numero da conta

            # Verifica se o número da conta esta disponivel
            if numero_conta not in cls.contas_existentes:
                # Adiciona o numero da conta na lista de contas existentes
                cls.contas_existentes.add(numero_conta) 
                # Cria a conta do cliente
                nova_conta = cls(cliente, numero_conta)

                cliente.adicionar_conta(nova_conta)
                return nova_conta

class ContaCorrente(Conta):

    def __init__(self, cliente, numero, limite=500, limite_saques=3):
        super().__init__(cliente, numero)
        self.limite = limite
        self.limite_saque = limite_saques

    def sacar(self, valor, conta):

        numero_saques = len(
            [transacao for transacao in self.historico._transacoes if transacao["tipo"] == Saque.__name__]
        )
        
        if numero_saques >= self.limite_saque:
            print("[Error]: Limite de saque atingido!")
            return False

        if valor > self.limite:
            print("[Error]: Limite insuficiente!")
            return False

        return super().sacar(valor, conta)

    def __str__(self):
        return f"Agência: {self._agencia} CC: {self.numero} Titular: {self.cliente.nome}"