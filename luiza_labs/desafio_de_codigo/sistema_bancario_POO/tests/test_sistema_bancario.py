import subprocess
import sys
import unittest
from pathlib import Path

from models.cliente import PessoaFisica
from models.conta import ContaCorrente


PROJECT_DIR = Path(__file__).resolve().parents[1]


class ContaCorrenteTests(unittest.TestCase):
    def setUp(self):
        cliente = PessoaFisica("12345678901", "Teste", "01/01/2000", "Rua A")
        self.conta = ContaCorrente.nova_conta(cliente)

    def test_deposito_e_saque_sao_registrados_no_historico(self):
        self.assertTrue(self.conta.depositar(100, self.conta))
        self.assertTrue(self.conta.sacar(40, self.conta))

        self.assertEqual(
            [(item["tipo"], item["valor"]) for item in self.conta.historico.transacao],
            [("Deposito", 100), ("Saque", 40)],
        )
        self.assertEqual(self.conta._saldo, 60)

    def test_valores_nao_finitos_sao_rejeitados(self):
        for valor in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(valor=valor):
                self.assertFalse(self.conta.depositar(valor, self.conta))
                self.assertFalse(self.conta.sacar(valor, self.conta))
        self.assertEqual(self.conta._saldo, 0)
        self.assertEqual(self.conta.historico.transacao, [])

    def test_saque_respeita_limite_por_operacao_e_quantidade(self):
        self.assertTrue(self.conta.depositar(2000, self.conta))
        self.assertFalse(self.conta.sacar(501, self.conta))
        self.assertEqual(self.conta._saldo, 2000)

        for _ in range(3):
            self.assertTrue(self.conta.sacar(500, self.conta))
        self.assertFalse(self.conta.sacar(1, self.conta))


class MenuTests(unittest.TestCase):
    def run_app(self, input_text):
        return subprocess.run(
            [sys.executable, "-X", "utf8", "main.py"],
            cwd=PROJECT_DIR,
            input=input_text,
            text=True,
            encoding="utf-8",
            capture_output=True,
            check=False,
        )

    def test_extrato_e_saida_no_fluxo_normal(self):
        app = self.run_app(
            "Ana\n12345678901\n01/01/2000\nRua A\n"
            "5\n10\n2\n7\n"
        )

        self.assertEqual(app.returncode, 0, app.stderr)
        self.assertIn("Deposito", app.stdout)
        self.assertIn("R$ 10.00", app.stdout)
        self.assertIn("Obrigado por usar o banco", app.stdout)

    def test_entrada_nao_numerica_nao_encerra_o_programa(self):
        app = self.run_app(
            "Ana\n12345678901\n01/01/2000\nRua A\n"
            "5\nabc\n5\ninf\n7\n"
        )

        self.assertEqual(app.returncode, 0, app.stderr)
        self.assertIn("Informe um valor numérico válido", app.stdout)
        self.assertIn("Informe um valor finito", app.stdout)
        self.assertIn("Obrigado por usar o banco", app.stdout)

    def test_deposito_aceita_decimal_com_virgula(self):
        app = self.run_app(
            "Ana\n12345678901\n01/01/2000\nRua A\n"
            "5\n10,50\n1\n7\n"
        )

        self.assertEqual(app.returncode, 0, app.stderr)
        self.assertIn("Saldo atual: R$ 10.50", app.stdout)

    def test_nova_conta_se_torna_ativa(self):
        app = self.run_app(
            "Ana\n12345678901\n01/01/2000\nRua A\n"
            "5\n20\n4\n1\n5\n10\n1\n7\n"
        )

        self.assertEqual(app.returncode, 0, app.stderr)
        self.assertIn("Saldo atual: R$ 0.00", app.stdout)
        self.assertIn("Saldo atual: R$ 10.00", app.stdout)


if __name__ == "__main__":
    unittest.main()
