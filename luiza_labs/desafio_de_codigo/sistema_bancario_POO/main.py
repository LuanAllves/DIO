import math

from models.cliente import PessoaFisica
from models.conta import ContaCorrente


# === Variaveis de Controle ===
is_run = True
is_first_run = True


# === Constantes ===
NOME_DO_BANCO = "Banco Revander"
LARGURA = 31
SALDACAO = f"Olá, seja bem vindo ao banco {NOME_DO_BANCO}!"
DESPEDIDA = f"Obrigado por usar o banco {NOME_DO_BANCO}, até mais!"

MENU_PRINCIPAL = f"""
╔{'═' * LARGURA}╗
║{NOME_DO_BANCO:^{LARGURA}}║
╠{'═' * LARGURA}╣
║{'⇒ 1 - Consultar Saldo':<{LARGURA}}║
║{'⇒ 2 - Consultar Extrato':<{LARGURA}}║
║{'⇒ 3 - Informações de Conta':<{LARGURA}}║
║{'⇒ 4 - Criar Outra Conta':<{LARGURA}}║
║{'⇒ 5 - Deposito':<{LARGURA}}║
║{'⇒ 6 - Saque':<{LARGURA}}║
║{'⇒ 7 - Sair':<{LARGURA}}║
╚{'═' * LARGURA}╝
"""


# === Funções complementares ===
def criar_cliente():
    print("Por favor digite seu nome completo: ")
    nome = input()

    print("Agora digite seu CPF (São 11 números, sem traço ou ponto): ")
    cpf = input()

    print("Digite para mim sua data de nascimento (exemplo: 01/01/2001): ")
    nascimento = input()

    print("Agora vamos cadastrar o seu endereço: ")
    endereco = input()

    print("Aguarde um momento enquanto eu finalizo seu cadastro...")
    new_cliente = PessoaFisica(cpf, nome, nascimento, endereco)

    print(f"Cliente {nome} cadastrado com sucesso! Criando Conta Corrente...")
    new_conta = ContaCorrente.nova_conta(new_cliente)

    print(f"Conta Corrente criada com sucesso! Informações da conta: \n{new_conta}")

    return new_cliente, new_conta


def processar_entrada(conta, cliente):
    print(MENU_PRINCIPAL)
    entrada = input("Digite a opção desejada: ")

    conta_atual = conta

    if entrada == "1":
        print(f"╔{'═' * LARGURA}╗")
        print(f"║{conta_atual.saldo:^{LARGURA}}║")
        print(f"╚{'═' * LARGURA}╝")

    elif entrada == "2":
        transacoes = conta_atual.historico.transacao
        print(f"╔{'═' * LARGURA}╗")
        if transacoes:
            for transacao in transacoes:
                linha = (
                    f"{transacao['data']} | {transacao['tipo']} | "
                    f"R$ {transacao['valor']:.2f}"
                )
                print(f"║{linha:<{LARGURA}}║")
        else:
            print(f"║{'Sem Historico':^{LARGURA}}║")
        print(f"╚{'═' * LARGURA}╝")

    elif entrada == "3":
        print(f"╔{'═' * LARGURA}╗")
        print(f"║{' Titular: ' + cliente.nome:<{LARGURA}}║")
        print(f"║{' Agencia: ' + conta_atual.agencia:<{LARGURA}}║")
        for indice, this_conta in enumerate(cliente.contas, start=1):
            texto_linha = f"⇒ Conta {indice} - Nº {this_conta.numero}"
            print(f"║{texto_linha:^{LARGURA}}║")
        print(f"╚{'═' * LARGURA}╝")

    elif entrada == "4":
        conta_atual = conta_atual.nova_conta(cliente)
        nr_conta = conta_atual.numero
        if nr_conta:
            print(f"╔{'═' * LARGURA}╗")
            print(f"║{' Conta Criada com Sucesso!':<{LARGURA}}║")
            print(f"║{'⇒ Número da Conta: ' + nr_conta:^{LARGURA}}║")
            print(f"╚{'═' * LARGURA}╝")

        return conta_atual

    elif entrada == "5":
        try:
            valor_deposito = float(input("Digite o valor para Deposito: R$ ").strip().replace(",", "."))
        except ValueError:
            print("[Error]: Informe um valor numérico válido.")
            return conta_atual
        if not math.isfinite(valor_deposito):
            print("[Error]: Informe um valor finito.")
            return conta_atual
        conta_atual.depositar(valor_deposito, conta_atual)

    elif entrada == "6":
        try:
            valor_saque = float(input("Digite o valor para Saque: R$ ").strip().replace(",", "."))
        except ValueError:
            print("[Error]: Informe um valor numérico válido.")
            return conta_atual
        if not math.isfinite(valor_saque):
            print("[Error]: Informe um valor finito.")
            return conta_atual
        conta_atual.sacar(valor_saque, conta_atual)

    elif entrada in ("7", "q", "exit"):
        print(DESPEDIDA)
        return False

    else:
        print("[Error]: Opção Inválida!")
        return conta_atual

    return conta_atual

# Rodando o sistema em loop
while (is_run == True):

    if is_first_run == True:
        print(SALDACAO)
        is_first_run = False

        try:
            print("Vamos criar seu cadastro para o primeiro acesso.")
            new_cliente, new_conta = criar_cliente()
        except Exception as e:
            print(f"[Error]: {e}")
            continue

    conta_atual = processar_entrada(new_conta, new_cliente)
    if conta_atual is False:
        is_run = False
    else:
        new_conta = conta_atual