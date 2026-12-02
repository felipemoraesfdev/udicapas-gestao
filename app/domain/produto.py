"""Entidade Produto e enum Categoria.

Princípios aplicados:
- Ocultamento de informação: a quantidade em estoque só muda pelos métodos
  adicionar_estoque/remover_estoque (nunca é alterada "por fora").
- Prefira composição a herança: a categoria é um atributo (Categoria),
  em vez de criarmos subclasses Capinha, Pelicula, Smartwatch...
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional

from .excecoes import EstoqueInsuficienteError, RegraDeNegocioError


class Categoria(str, Enum):
    CAPINHA = "Capinha"
    PELICULA = "Película"
    SMARTWATCH = "Smartwatch"
    CARREGADOR = "Carregador / Cabo"
    FONE = "Fone de ouvido"
    ACESSORIO = "Acessório"

    @classmethod
    def from_value(cls, valor: str) -> "Categoria":
        for c in cls:
            if c.value == valor or c.name == valor:
                return c
        raise RegraDeNegocioError(f"Categoria inválida: {valor}")


@dataclass
class Produto:
    nome: str
    categoria: Categoria
    preco_custo: float
    preco_venda: float
    modelo_compativel: str = ""
    sku: str = ""
    estoque_minimo: int = 3
    id: Optional[int] = None
    _quantidade: int = field(default=0, repr=False)

    def __post_init__(self) -> None:
        self.validar()

    # ---- regras de negócio -------------------------------------------------
    def validar(self) -> None:
        if not self.nome or not self.nome.strip():
            raise RegraDeNegocioError("O nome do produto é obrigatório.")
        if self.preco_venda <= 0:
            raise RegraDeNegocioError("O preço de venda deve ser maior que zero.")
        if self.preco_custo < 0:
            raise RegraDeNegocioError("O preço de custo não pode ser negativo.")
        if self.estoque_minimo < 0:
            raise RegraDeNegocioError("O estoque mínimo não pode ser negativo.")
        if self._quantidade < 0:
            raise RegraDeNegocioError("A quantidade não pode ser negativa.")

    @property
    def quantidade(self) -> int:
        return self._quantidade

    def adicionar_estoque(self, quantidade: int) -> None:
        if quantidade <= 0:
            raise RegraDeNegocioError("A quantidade de entrada deve ser positiva.")
        self._quantidade += quantidade

    def remover_estoque(self, quantidade: int) -> None:
        if quantidade <= 0:
            raise RegraDeNegocioError("A quantidade deve ser positiva.")
        if quantidade > self._quantidade:
            raise EstoqueInsuficienteError(
                f"Estoque insuficiente para '{self.nome}': "
                f"disponível {self._quantidade}, solicitado {quantidade}."
            )
        self._quantidade -= quantidade

    def esta_com_estoque_baixo(self) -> bool:
        return self._quantidade <= self.estoque_minimo

    def margem_lucro(self) -> float:
        """Margem percentual sobre o preço de venda."""
        if self.preco_venda == 0:
            return 0.0
        return round((self.preco_venda - self.preco_custo) / self.preco_venda * 100, 1)

    def combina_com(self, termo: str) -> bool:
        termo = (termo or "").lower().strip()
        if not termo:
            return True
        alvo = f"{self.nome} {self.modelo_compativel} {self.sku}".lower()
        return all(parte in alvo for parte in termo.split())
