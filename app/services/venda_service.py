"""US05 — Registrar venda  |  US09 — Comprovante de venda."""
from __future__ import annotations

from datetime import date
from typing import Optional

from app.domain.excecoes import NaoEncontradoError, RegraDeNegocioError
from app.domain.pagamento import obter_forma_pagamento
from app.domain.venda import Venda
from app.repositories.base import RepositorioClientes, RepositorioProdutos, RepositorioVendas

from .estoque_service import EstoqueService


class VendaService:
    def __init__(self, vendas: RepositorioVendas, produtos: RepositorioProdutos,
                 clientes: RepositorioClientes, estoque: EstoqueService) -> None:
        self._vendas = vendas
        self._produtos = produtos
        self._clientes = clientes
        self._estoque = estoque

    def registrar(self, vendedor_id: int, itens: list[dict], forma_pagamento: str,
                  cliente_id: Optional[int] = None) -> Venda:
        """itens = [{"produto_id": 1, "quantidade": 2}, ...]"""
        if cliente_id is not None and self._clientes.buscar_por_id(cliente_id) is None:
            raise NaoEncontradoError("Cliente não encontrado.")

        venda = Venda(vendedor_id, obter_forma_pagamento(forma_pagamento), cliente_id)
        produtos_afetados = {}
        for item in itens:
            produto_id, quantidade = int(item["produto_id"]), int(item["quantidade"])
            produto = produtos_afetados.get(produto_id) or self._produtos.buscar_por_id(produto_id)
            if produto is None:
                raise NaoEncontradoError(f"Produto #{produto_id} não encontrado.")
            # 1º valida TUDO em memória: se algum item não tiver estoque, nada é gravado
            produto.remover_estoque(quantidade)
            venda.adicionar_item(produto, quantidade)
            produtos_afetados[produto_id] = produto
        venda.validar()

        self._vendas.salvar(venda)
        for item in venda.itens:
            produto = produtos_afetados[item.produto_id]
            self._produtos.salvar(produto)
            self._estoque.registrar_saida_por_venda(produto, item.quantidade, venda.id)
        return venda

    def obter(self, venda_id: int) -> Venda:
        venda = self._vendas.buscar_por_id(venda_id)
        if venda is None:
            raise NaoEncontradoError("Venda não encontrada.")
        return venda

    def listar(self, inicio: Optional[date] = None, fim: Optional[date] = None) -> list[Venda]:
        if inicio and fim and inicio > fim:
            raise RegraDeNegocioError("A data inicial não pode ser depois da final.")
        return self._vendas.listar(inicio, fim)
