"""US02 — Cadastro de produtos  |  US03 — Busca e filtro do catálogo."""
from __future__ import annotations

from typing import Optional

from app.domain.excecoes import NaoEncontradoError
from app.domain.produto import Categoria, Produto
from app.repositories.base import RepositorioProdutos


class ProdutoService:
    def __init__(self, produtos: RepositorioProdutos) -> None:
        self._produtos = produtos

    def cadastrar(self, dados: dict) -> Produto:
        produto = Produto(
            nome=dados["nome"].strip(),
            categoria=Categoria.from_value(dados["categoria"]),
            preco_custo=float(dados.get("preco_custo") or 0),
            preco_venda=float(dados["preco_venda"]),
            modelo_compativel=(dados.get("modelo_compativel") or "").strip(),
            sku=(dados.get("sku") or "").strip().upper(),
            estoque_minimo=int(dados.get("estoque_minimo") or 3),
        )
        return self._produtos.salvar(produto)

    def editar(self, produto_id: int, dados: dict) -> Produto:
        atual = self.obter(produto_id)
        editado = Produto(
            nome=dados["nome"].strip(),
            categoria=Categoria.from_value(dados["categoria"]),
            preco_custo=float(dados.get("preco_custo") or 0),
            preco_venda=float(dados["preco_venda"]),
            modelo_compativel=(dados.get("modelo_compativel") or "").strip(),
            sku=(dados.get("sku") or "").strip().upper(),
            estoque_minimo=int(dados.get("estoque_minimo") or 3),
            id=atual.id,
            _quantidade=atual.quantidade,  # quantidade só muda via estoque/vendas
        )
        return self._produtos.salvar(editado)

    def obter(self, produto_id: int) -> Produto:
        produto = self._produtos.buscar_por_id(produto_id)
        if produto is None:
            raise NaoEncontradoError("Produto não encontrado.")
        return produto

    def remover(self, produto_id: int) -> None:
        self.obter(produto_id)
        self._produtos.remover(produto_id)

    def buscar(self, termo: str = "", categoria: Optional[str] = None,
               somente_disponiveis: bool = False) -> list[Produto]:
        resultado = [p for p in self._produtos.listar() if p.combina_com(termo)]
        if categoria:
            cat = Categoria.from_value(categoria)
            resultado = [p for p in resultado if p.categoria == cat]
        if somente_disponiveis:
            resultado = [p for p in resultado if p.quantidade > 0]
        return resultado

    def modelos_cadastrados(self) -> list[str]:
        return sorted({p.modelo_compativel for p in self._produtos.listar() if p.modelo_compativel})
