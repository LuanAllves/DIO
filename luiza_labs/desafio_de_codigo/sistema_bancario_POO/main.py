from models.cliente import PessoaFisica
from models.conta import ContaCorrente
#from .models.transacional import Historico, Deposito, Saque


# === Funções complementares ===
def criar_cliente():
    pass

# === Variaveis de Controle ===
is_run = True

# === Constantes ===

NOME_DO_BANCO = "Revander"

SALDACAO = f"Olá, seja bem vindo ao banco {NOME_DO_BANCO}! \nMe diga, você é novo por aqui? (S/N)"
DESPEDIDA = f"Obrigado por usar o banco {NOME_DO_BANCO}, até mais!"

MENU_PRINCIPAL = f"""
1 - Consultar Saldo
2 - Consultar Extrato
3 - Informações Sobre sua Conta
4 - Cadastrar Outra Conta
5 - Deposito
6 - Saque
"""

# Rodando o sistema em loop
while (is_run == True):
    print(SALDACAO)
    entrada = input()
    if (entrada == "S"):
        print("Vamos criar seu cadastro para o primeiro acesso.")
        print("Por favor digite seu nome completo: ")
        nome = input()

        print("Agora digite seu CPF (São 11 números, sem traço ou ponto): ")
        cpf = input()

        print("Digite para mim sua data de nascimento (exemplo: 01/01/2001): ")
        nascimento = input()

        print("Agora vamos cadastrar o seu endereço: ")
        endereco = input()

        try:
            print("Aguarde um momento enquanto eu finalizo seu cadastro...")
            new_cliente = PessoaFisica(cpf, nome, nascimento, endereco)
            print(f"Cliente {nome} cadastrado com sucesso! Criando Conta Corrente...")
            new_conta = ContaCorrente.nova_conta(new_cliente)
            print(f"Conta Corrente criada com sucesso! Informações da conta: \n{new_conta}")

        except Exception as e:
            print(f"[Error]: {e}")

    elif (entrada == "N"):
        print(MENU_PRINCIPAL)
        entrada = input()

    else:
        print("Opção inválida!")

    if (input == 'q' or input == 'exit'):
        print(DESPEDIDA)
        is_run = False