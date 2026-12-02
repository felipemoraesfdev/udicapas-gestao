"""Testes de unidade das regras de negócio (camada de domínio)."""
import unittest

from app.domain.cliente import Cliente
from app.domain.excecoes import EstoqueInsuficienteError, RegraDeNegocioError
from app.domain.pagamento import CartaoCredito, Dinheiro, FORMAS_PAGAMENTO, Pix
from app.domain.produto import Categoria, Produto
from app.domain.venda import Venda


def capinha(qtd=10, minimo=3):
    p = Produto("Capinha Teste", Categoria.CAPINHA, 10.0, 40.0, "iPhone 15", "CAP-T", minimo, id=1)
    if qtd:
        p.adicionar_estoque(qtd)
    return p


class TestProduto(unittest.TestCase):
    def test_nao_aceita_preco_de_venda_zero(self):
        with self.assertRaises(RegraDeNegocioError):
            Produto("X", Categoria.CAPINHA, 1.0, 0.0)

    def test_nao_aceita_nome_vazio(self):
        with self.assertRaises(RegraDeNegocioError):
            Produto("  ", Categoria.PELICULA, 1.0, 10.0)

    def test_entrada_e_saida_de_estoque(self):
        p = capinha(qtd=5)
        p.adicionar_estoque(3)
        p.remover_estoque(6)
        self.assertEqual(p.quantidade, 2)

    def test_nao_vende_mais_do_que_tem(self):
        p = capinha(qtd=2)
        with self.assertRaises(EstoqueInsuficienteError):
            p.remover_estoque(3)
        self.assertEqual(p.quantidade, 2)  # estado preservado

    def test_alerta_de_estoque_baixo(self):
        self.assertTrue(capinha(qtd=3, minimo=3).esta_com_estoque_baixo())
        self.assertFalse(capinha(qtd=4, minimo=3).esta_com_estoque_baixo())

    def test_margem_de_lucro(self):
        self.assertEqual(capinha().margem_lucro(), 75.0)

    def test_busca_por_modelo_e_nome(self):
        p = capinha()
        self.assertTrue(p.combina_com("iphone 15"))
        self.assertTrue(p.combina_com("capinha iphone"))
        self.assertFalse(p.combina_com("galaxy"))

    def test_categoria_invalida(self):
        with self.assertRaises(RegraDeNegocioError):
            Categoria.from_value("Geladeira")


class TestVendaEPagamento(unittest.TestCase):
    def test_total_com_pix_tem_5_por_cento_de_desconto(self):
        v = Venda(vendedor_id=1, forma_pagamento=Pix())
        v.adicionar_item(capinha(), 2)  # 2 x 40 = 80
        self.assertEqual(v.subtotal, 80.0)
        self.assertEqual(v.total, 76.0)
        self.assertEqual(v.desconto, 4.0)

    def test_total_em_dinheiro_sem_desconto(self):
        v = Venda(1, Dinheiro())
        v.adicionar_item(capinha(), 1)
        self.assertEqual(v.total, 40.0)

    def test_mesmo_produto_soma_quantidade(self):
        v = Venda(1, CartaoCredito())
        p = capinha()
        v.adicionar_item(p, 1)
        v.adicionar_item(p, 2)
        self.assertEqual(len(v.itens), 1)
        self.assertEqual(v.quantidade_itens, 3)

    def test_venda_vazia_e_invalida(self):
        with self.assertRaises(RegraDeNegocioError):
            Venda(1, Pix()).validar()

    def test_liskov_todas_as_formas_respeitam_o_contrato(self):
        for forma in FORMAS_PAGAMENTO.values():
            total = forma.calcular_total(100.0)
            self.assertGreaterEqual(total, 0)
            self.assertLessEqual(total, 100.0)


class TestCliente(unittest.TestCase):
    def test_telefone_formatado(self):
        self.assertEqual(Cliente("Ana", "34991234567").telefone_formatado, "(34) 99123-4567")

    def test_telefone_invalido(self):
        with self.assertRaises(RegraDeNegocioError):
            Cliente("Ana", "1234")


if __name__ == "__main__":
    unittest.main()
