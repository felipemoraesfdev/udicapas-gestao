"""Entidade Cliente."""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Optional

from .excecoes import RegraDeNegocioError


@dataclass
class Cliente:
    nome: str
    telefone: str = ""
    email: str = ""
    observacoes: str = ""
    id: Optional[int] = None

    def __post_init__(self) -> None:
        if not self.nome or not self.nome.strip():
            raise RegraDeNegocioError("O nome do cliente é obrigatório.")
        self.nome = self.nome.strip()
        if self.email and "@" not in self.email:
            raise RegraDeNegocioError("E-mail do cliente inválido.")
        digitos = re.sub(r"\D", "", self.telefone or "")
        if self.telefone and len(digitos) not in (10, 11):
            raise RegraDeNegocioError("Telefone deve ter DDD + número (10 ou 11 dígitos).")

    @property
    def telefone_formatado(self) -> str:
        d = re.sub(r"\D", "", self.telefone or "")
        if len(d) == 11:
            return f"({d[:2]}) {d[2:7]}-{d[7:]}"
        if len(d) == 10:
            return f"({d[:2]}) {d[2:6]}-{d[6:]}"
        return self.telefone
