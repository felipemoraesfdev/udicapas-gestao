"""Entidade Usuario (funcionário da loja que acessa o sistema)."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Optional

from werkzeug.security import check_password_hash, generate_password_hash

from .excecoes import RegraDeNegocioError


class Perfil(str, Enum):
    GERENTE = "Gerente"
    VENDEDOR = "Vendedor"


@dataclass
class Usuario:
    nome: str
    email: str
    perfil: Perfil
    senha_hash: str = ""
    id: Optional[int] = None

    def __post_init__(self) -> None:
        if not self.nome.strip():
            raise RegraDeNegocioError("O nome do usuário é obrigatório.")
        if "@" not in self.email:
            raise RegraDeNegocioError("E-mail inválido.")
        self.email = self.email.strip().lower()

    def definir_senha(self, senha: str) -> None:
        if len(senha) < 6:
            raise RegraDeNegocioError("A senha deve ter pelo menos 6 caracteres.")
        self.senha_hash = generate_password_hash(senha)

    def verificar_senha(self, senha: str) -> bool:
        return bool(self.senha_hash) and check_password_hash(self.senha_hash, senha)

    def eh_gerente(self) -> bool:
        return self.perfil == Perfil.GERENTE
