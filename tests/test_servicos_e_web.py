"""Testes de integração: serviços + banco SQLite em memória + rotas web."""
import json
import unittest

from app import create_app
from app.container import Container
from app.domain.excecoes import CredenciaisInvalidasError, EstoqueInsuficienteError
from app.domain.usuario import Perfil


class TestServicos(unittest.TestCase):
    def setUp(self):
        self.c = Container(":memory:")
        self.vendedor = self.c.auth.cadastrar("Vend", "v@loja.com", "segredo1", Perfil.VENDEDOR)
        self.p = self.c.produtos.cadastrar({"nome": "Película 3D", "categoria": "Película",
                                            "preco_venda": "30", "preco_custo": "5",
                                            "modelo_compativel": "Galaxy A54", "estoque_minimo": "2"})
        self.c.estoque.registrar_entrada(self.p.id, 5, "NF 1")

    def test_login_com_senha_errada(self):
        with self.assertRaises(CredenciaisInvalidasError):
            self.c.auth.autenticar("v@loja.com", "errada")

    def test_login_correto(self):
        self.assertEqual(self.c.auth.autenticar("V@LOJA.com", "segredo1").id, self.vendedor.id)

    def test_venda_baixa_estoque_e_registra_movimentacao(self):
        venda = self.c.vendas.registrar(self.vendedor.id, [{"produto_id": self.p.id, "quantidade": 2}], "PIX")
        self.assertEqual(self.c.produtos.obter(self.p.id).quantidade, 3)
        self.assertEqual(venda.total, 57.0)
        tipos = [m.tipo.value for m in self.c.estoque.historico()]
        self.assertIn("Saída", tipos)

    def test_venda_sem_estoque_nao_grava_nada(self):
        with self.assertRaises(EstoqueInsuficienteError):
            self.c.vendas.registrar(self.vendedor.id, [{"produto_id": self.p.id, "quantidade": 99}], "PIX")
        self.assertEqual(self.c.produtos.obter(self.p.id).quantidade, 5)
        self.assertEqual(self.c.vendas.listar(), [])

    def test_alerta_aparece_quando_estoque_fica_baixo(self):
        self.c.vendas.registrar(self.vendedor.id, [{"produto_id": self.p.id, "quantidade": 3}], "DINHEIRO")
        self.assertEqual([p.id for p in self.c.estoque.produtos_em_alerta()], [self.p.id])

    def test_filtro_por_categoria_e_modelo(self):
        self.c.produtos.cadastrar({"nome": "Capinha", "categoria": "Capinha", "preco_venda": "40",
                                   "modelo_compativel": "iPhone 15"})
        self.assertEqual(len(self.c.produtos.buscar("a54")), 1)
        self.assertEqual(len(self.c.produtos.buscar(categoria="Capinha")), 1)

    def test_historico_do_cliente(self):
        cli = self.c.clientes.cadastrar({"nome": "Ana", "telefone": "34991234567"})
        self.c.vendas.registrar(self.vendedor.id, [{"produto_id": self.p.id, "quantidade": 1}], "PIX", cli.id)
        self.assertEqual(len(self.c.clientes.historico(cli.id)), 1)

    def test_dashboard(self):
        self.c.vendas.registrar(self.vendedor.id, [{"produto_id": self.p.id, "quantidade": 1}], "DINHEIRO")
        r = self.c.dashboard.resumo()
        self.assertEqual(r.vendas_hoje, 1)
        self.assertEqual(r.faturamento_hoje, 30.0)
        self.assertEqual(r.mais_vendidos[0], ("Película 3D", 1))


class TestWeb(unittest.TestCase):
    def setUp(self):
        self.app = create_app(":memory:", popular=True)
        self.app.config["TESTING"] = True
        self.web = self.app.test_client()

    def entrar(self, email="gerente@udicapas.com"):
        return self.web.post("/login", data={"email": email, "senha": "udicapas123"})

    def test_redireciona_para_login_sem_sessao(self):
        self.assertEqual(self.web.get("/").status_code, 302)

    def test_login_invalido(self):
        r = self.web.post("/login", data={"email": "gerente@udicapas.com", "senha": "x"})
        self.assertEqual(r.status_code, 401)

    def test_paginas_principais_do_gerente(self):
        self.entrar()
        for url in ["/", "/produtos/", "/produtos/novo", "/estoque/", "/vendas/", "/vendas/nova", "/clientes/"]:
            self.assertEqual(self.web.get(url).status_code, 200, url)

    def test_vendedor_nao_acessa_estoque(self):
        self.entrar("vendedor@udicapas.com")
        self.assertEqual(self.web.get("/estoque/").status_code, 403)
        self.assertEqual(self.web.get("/vendas/nova").status_code, 200)

    def test_fluxo_de_venda_pela_web(self):
        self.entrar()
        produto = json.loads(self.web.get("/produtos/api/busca?q=CAP-IP15-TR").data)[0]
        r = self.web.post("/vendas/nova", data={
            "itens": json.dumps([{"produto_id": produto["id"], "quantidade": 1}]), "forma_pagamento": "PIX"})
        self.assertEqual(r.status_code, 302)
        self.assertIn("/comprovante", r.location)
        self.assertIn("UDICAPAS", self.web.get(r.location).get_data(as_text=True))


if __name__ == "__main__":
    unittest.main()
