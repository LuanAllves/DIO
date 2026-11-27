class Cliente():
    def __init__(self, endereco):
        self.contas = []
        self.endereco = endereco

    def realizar_transacao(self, conta, transacao):
        transacao.registrar(conta)

    def adicionar_conta(self, conta):
        self.contas.append(conta)


class PessoaFisica(Cliente):
    def __init__(self, cpf, nome, nascimento, endereco):
        super().__init__(endereco)
        self.documento = cpf
        self.nome = nome
        self.nascimento = nascimento

    def __str__(self):
        return f"|Nome: {self.nome} | Documento: {self.documento} | Nascimento: {self.nascimento}"