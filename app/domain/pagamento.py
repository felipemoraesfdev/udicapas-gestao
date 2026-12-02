"""Formas de pagamento.

Princípio Aberto/Fechado: a Venda depende da abstração FormaPagamento.
Para criar uma nova forma (ex.: crediário), basta criar uma nova subclasse
e registrá-la em FORMAS_PAGAMENTO — sem alterar a classe Venda.

Princípio de Substituição de Liskov: todas as subclasses respeitam o
contrato de calcular_total (recebem um valor >= 0 e devolvem um valor >= 0).
"""
from __future__ import annotations

from abc import ABC, abstractmethod


class FormaPagamento(ABC):
    codigo: str = ""
    descricao: str = ""

    @abstractmethod
    def calcular_total(self, subtotal: float) -> float:
        """Recebe o subtotal da venda e devolve o valor final a pagar."""

    def desconto(self, subtotal: float) -> float:
        return round(subtotal - self.calcular_total(subtotal), 2)


class Dinheiro(FormaPagamento):
    codigo, descricao = "DINHEIRO", "Dinheiro"

    def calcular_total(self, subtotal: float) -> float:
        return round(subtotal, 2)


class Pix(FormaPagamento):
    """Pix tem 5% de desconto (política comercial da loja)."""
    codigo, descricao = "PIX", "Pix (5% de desconto)"
    PERCENTUAL_DESCONTO = 0.05

    def calcular_total(self, subtotal: float) -> float:
        return round(subtotal * (1 - self.PERCENTUAL_DESCONTO), 2)


class CartaoDebito(FormaPagamento):
    codigo, descricao = "DEBITO", "Cartão de débito"

    def calcular_total(self, subtotal: float) -> float:
        return round(subtotal, 2)


class CartaoCredito(FormaPagamento):
    codigo, descricao = "CREDITO", "Cartão de crédito"

    def calcular_total(self, subtotal: float) -> float:
        return round(subtotal, 2)


FORMAS_PAGAMENTO: dict[str, FormaPagamento] = {
    f.codigo: f for f in (Pix(), Dinheiro(), CartaoDebito(), CartaoCredito())
}


def obter_forma_pagamento(codigo: str) -> FormaPagamento:
    from .excecoes import RegraDeNegocioError

    try:
        return FORMAS_PAGAMENTO[codigo]
    except KeyError:
        raise RegraDeNegocioError(f"Forma de pagamento inválida: {codigo}") from None
