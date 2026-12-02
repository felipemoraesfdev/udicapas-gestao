"""Registro de movimentação de estoque (entradas de mercadoria e saídas por venda)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional


class TipoMovimentacao(str, Enum):
    ENTRADA = "Entrada"
    SAIDA = "Saída"


@dataclass
class Movimentacao:
    produto_id: int
    tipo: TipoMovimentacao
    quantidade: int
    observacao: str = ""
    data: datetime = field(default_factory=datetime.now)
    id: Optional[int] = None
    nome_produto: str = ""
