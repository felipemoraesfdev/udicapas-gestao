"""US04 — Entrada de mercadorias  |  US06 — Alerta de estoque baixo."""
from __future__ import annotations

from app.domain.movimentacao import Movimentacao, TipoMovimentacao
from app.domain.produto import Produto
from app.repositories.base import RepositorioMovimentacoes, RepositorioProdutos

from .produto_service import ProdutoService


class EstoqueService:
    def __init__(self, produtos: RepositorioProdutos, movimentacoes: RepositorioMovimentacoes,
                 produto_service: ProdutoService) -> None:
        self._produtos = produtos
        self._movimentacoes = movimentacoes
        self._produto_service = produto_service

    def registrar_entrada(self, produto_id: int, quantidade: int, observacao: str = "") -> Produto:
        produto = self._produto_service.obter(produto_id)
        produto.adicionar_estoque(quantidade)  # valida quantidade > 0
        self._produtos.salvar(produto)
        self._movimentacoes.salvar(
            Movimentacao(produto.id, TipoMovimentacao.ENTRADA, quantidade, observacao.strip())
        )
        return produto

    def registrar_saida_por_venda(self, produto: Produto, quantidade: int, venda_id: int) -> None:
        self._movimentacoes.salvar(
            Movimentacao(produto.id, TipoMovimentacao.SAIDA, quantidade, f"Venda #{venda_id}")
        )

    def produtos_em_alerta(self) -> list[Produto]:
        alerta = [p for p in self._produtos.listar() if p.esta_com_estoque_baixo()]
        return sorted(alerta, key=lambda p: (p.quantidade, p.nome))

    def historico(self, limite: int = 50) -> list[Movimentacao]:
        return self._movimentacoes.listar(limite)

    def valor_total_em_estoque(self) -> float:
        return round(sum(p.quantidade * p.preco_custo for p in self._produtos.listar()), 2)
