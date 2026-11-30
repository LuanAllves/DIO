# Sistema Bancário POO

Aplicação de terminal em Python que simula o cadastro de clientes pessoa física e a operação de contas correntes. O projeto organiza o domínio em três componentes:

- `PessoaFisica`, que representa o titular e os dados basicos do cliente;
- `Conta` e `ContaCorrente`, que representam saldo, limite e criacao de contas;
- `Historico`, `Deposito` e `Saque`, que representam as transacoes realizadas.

> Estado da implementação: protótipo funcional em memória. Os dados existem apenas durante a execução do programa e são perdidos ao encerrá-lo.

## Funcionalidades atuais

- Cadastro inicial de um cliente pessoa fisica com nome, CPF, data de nascimento e endereco.
- Criacao automatica da primeira conta corrente:
  - agencia fixa `0001`;
  - numero no formato `00000-0`;
  - saldo inicial igual a zero.
- Criação de contas correntes adicionais para o mesmo cliente.
- Consulta de saldo.
- Consulta do extrato da conta em uso.
- Exibicao do nome do titular, da agencia e dos numeros das contas cadastradas.
- Depósito em conta registrado no histórico como `Deposito`.
- Saque em conta corrente com validacoes:
  - valor maior que zero;
  - saldo suficiente;
  - limite de R$ 500,00 por saque;
  - limite de três saques por conta;
- Encerramento do programa pelas opções `7`, `q` ou `exit`.

## Arquitetura do projeto

```text
desafio_de_codigo/
|-- README.md
`-- sistema_bancario_POO/
    |-- main.py
    |-- models/
    |   |-- cliente.py
    |   |-- conta.py
    |   `-- transacional.py
    `-- tests/
        `-- test_sistema_bancario.py
```

- `main.py`: interface de terminal e fluxo principal do programa.
- `models/cliente.py`: classes `Cliente` e `PessoaFisica`.
- `models/conta.py`: classes `Conta` e `ContaCorrente`, mais as regras de saldo e limites.
- `models/transacional.py`: historico e tipos de transacao.
- `tests/test_sistema_bancario.py`: testes automatizados para regras de conta e fluxos do menu.

## Como executar

Entre no diretório `sistema_bancario_POO` e execute:

```bash
cd sistema_bancario_POO
python main.py
```

Para executar os testes automatizados, a partir do mesmo diretorio:

```bash
python -m unittest discover -s tests -v
```

Ao iniciar, o programa solicita o cadastro do titular e cria a primeira conta. Em seguida, apresenta um menu com as seguintes opcoes:

| Opcao | Acao |
|---|---|
| 1 | Consultar saldo |
| 2 | Consultar extrato |
| 3 | Consultar informacoes de conta |
| 4 | Criar outra conta para o cliente |
| 5 | Realizar deposito |
| 6 | Realizar saque |
| 7 | Encerrar o programa |
| q ou exit | Encerrar o programa |

## Regras implementadas

- O depósito precisa ser maior que R$ 0,00.
- O saque precisa ser maior que R$ 0,00 e nao pode ultrapassar o saldo.
- Cada conta corrente permite saques de ate R$ 500,00.
- A conta corrente registra ate tres saques por execucao do programa.
- Os numeros de conta sao gerados com cinco digitos e um digito verificador aleatorios.
- A lista de numeros gerados impede repeticao durante a execucao atual do processo.
- Os depositos e saques bem-sucedidos sao registrados no historico com tipo, valor, data e conta.

## Bugs e limitacoes conhecidos

### Pendencias confirmadas no codigo atual

Os itens abaixo sao pendencias verificadas no estado atual do projeto:

- O extrato apresenta data, tipo e valor, mas sua apresentação ainda é simples e pode ultrapassar a largura da moldura do menu.
- Não existe seleção entre todas as contas cadastradas; a conta recém-criada passa a ser a ativa, mas não há opção para alternar depois entre contas anteriores.
- Clientes e contas nao sao persistidos entre execucoes.
- Os dados de cadastro nao passam por validacao consistente. CPF, nome, data de nascimento e endereco nao possuem formato nem unicidade garantidos.
- O saldo exposto pela propriedade `saldo` já vem formatado como texto, embora o valor interno seja numérico.
- Os limites sao recalculados lendo o historico em memoria. A contagem nao distingue periodos ou reinicia somente com uma nova conta/processo.
- `Conta.contas_existentes` mantem o controle global dos numeros durante o processo, mas nao garante uma estrategia persistente de identificacao.
- Nao ha opcao para reiniciar ou cancelar um cadastro.
- Os caracteres gráficos da interface podem não ser exibidos corretamente por consoles Windows que utilizam uma codificação diferente de UTF-8.

## Melhorias sugeridas

Prioridade alta:

1. Ampliar os testes automatizados para validacao de cadastro, historico e casos limite.
2. Permitir selecionar qualquer conta cadastrada e alternar a conta ativa.
3. Melhorar a apresentação do extrato e centralizar seu formato no modelo.

Prioridade media:

- Validar CPF, nome e data de nascimento.
- Impedir CPF duplicado e impedir a criacao de contas invalidas.
- Separar interface de terminal e regras de negocio.
- Usar `Decimal` para representar valores monetarios com precisao apropriada para dinheiro.
- Adicionar persistencia em arquivo JSON ou banco de dados.
- Implementar mensagens de retorno consistentes para todas as operacoes.
- Remover `is_run` e variaveis globais desnecessarias do fluxo principal.

Prioridade futura:

- Criar uma camada de testes com `pytest`.
- Adicionar autenticacao, identificacao por CPF e confirmacao das operacoes.
- Extrair constantes e configuracoes de limite para um arquivo de configuracao.
- Evoluir o terminal para uma interface web ou API.
- Adicionar auditoria e registro completo das transacoes.
