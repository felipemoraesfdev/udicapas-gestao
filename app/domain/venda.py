"""Entidades Venda e ItemVenda."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

from .excecoes import RegraDeNegocioError
from .pagamento import FormaPagamento
from .produto import Produto


@dataclass
class ItemVenda:
    produto_id: int
    nome_produto: str
    quantidade: int
    preco_unitario: float

    def __post_init__(self) -> None:
        if self.quantidade <= 0:
            raise RegraDeNegocioError("A quantidade de cada item deve ser positiva.")

    @property
    def subtotal(self) -> float:
        return round(self.quantidade * self.preco_unitario, 2)


@dataclass
class Venda:
    vendedor_id: int
    forma_pagamento: FormaPagamento
    cliente_id: Optional[int] = None
    data: datetime = field(default_factory=datetime.now)
    id: Optional[int] = None
    itens: list[ItemVenda] = field(default_factory=list)
    # preenchidos pela camada de persistência para exibição
    nome_cliente: str = ""
    nome_vendedor: str = ""

    def adicionar_item(self, produto: Produto, quantidade: int) -> None:
        """Adiciona um produto; se ele já estiver na venda, soma a quantidade."""
        for item in self.itens:
            if item.produto_id == produto.id:
                item.quantidade += quantidade
                return
        self.itens.append(
            ItemVenda(produto.id, produto.nome, quantidade, produto.preco_venda)
        )

    @property
    def subtotal(self) -> float:
        return round(sum(i.subtotal for i in self.itens), 2)

    @property
    def total(self) -> float:
        return self.forma_pagamento.calcular_total(self.subtotal)

    @property
    def desconto(self) -> float:
        return self.forma_pagamento.desconto(self.subtotal)

    @property
    def quantidade_itens(self) -> int:
        return sum(i.quantidade for i in self.itens)

    def validar(self) -> None:
        if not self.itens:
            raise RegraDeNegocioError("A venda precisa ter pelo menos um item.")
