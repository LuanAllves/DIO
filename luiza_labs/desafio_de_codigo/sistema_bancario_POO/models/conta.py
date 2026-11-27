import random
from .transacional import Historico, Saque


class Conta:
    contas_existentes = set()

    # Construtor
    def __init__(self, cliente, numero):
        self._cliente = cliente
        self._historico = Historico()
        self._numero = numero
        self._saldo = 0.00
        self._agencia = "0001"

    @property
    def saldo(self):
        return self._saldo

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
    def sacar(self, valor):
        if valor <= 0:
            print("[Error]: Não foi possivel efetuar o saque. Informe um valor maior que R$ 0,00")
            return False

        if valor > self._saldo:
            print("[Error]: Saldo insuficiente!")
            return False

        try:
            self._saldo -= valor
            print("[OK]: Saque efetuado com sucesso!")
            return True
        except Exception as e:
            print("[Error]: Não possivel efetuar o saque. Erro desconhecido!")
            return False
        
    # Metodo de Deposito
    def depositar(self, valor):
        if valor <= 0:
            print("Não foi possivel efetuar o deposito. Informe um valor maior que R$ 0,00")
            return False

        try:
            self._saldo += valor
            print("[OK]: Deposito efetuado com sucesso!")
            return True
        except Exception as e:
            print("[Error]: Não possivel efetuar o deposito. Erro desconhecido!")
            return False

    # Metodo de Extrato
    def saldo(self): # Só retorna saldo no momento, mas isso futuramente será um extrato
        return f"Saldo: {self.saldo}"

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
                # Feedback para o usuario
                print(f"[OK]: Conta criada com sucesso! Número da conta: {numero_conta}")
                return nova_conta

class ContaCorrente(Conta):

    def __init__(self, cliente, numero, limite=500, limite_saques=3):
        super().__init__(cliente, numero)
        self.limite = limite
        self.limite_saque = limite_saques

    def sacar(self, valor):

        numero_saques = len(
            [transacao for transacao in self.historico.transacoes if transacao["tipo"] == Saque.__name__]
        )
        
        if valor > self.limite_saque:
            print("[Error]: Limite de saque atingido!")
            return False

        if valor > self.limite:
            print("[Error]: Limite insuficiente!")
            return False

        return super().sacar(valor)

    def __str__(self):
        return f"""\
            Agência:\t{self._agencia}
            CC:\t\t{self.numero}
            Titular:\t{self.cliente.nome}
        """