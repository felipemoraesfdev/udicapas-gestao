"""US01 — Autenticação de funcionários."""
from __future__ import annotations

from app.domain.excecoes import CredenciaisInvalidasError, RegraDeNegocioError
from app.domain.usuario import Perfil, Usuario
from app.repositories.base import RepositorioUsuarios


class AuthService:
    def __init__(self, usuarios: RepositorioUsuarios) -> None:
        self._usuarios = usuarios

    def autenticar(self, email: str, senha: str) -> Usuario:
        usuario = self._usuarios.buscar_por_email(email or "")
        if usuario is None or not usuario.verificar_senha(senha or ""):
            # mensagem genérica de propósito (não revela se o e-mail existe)
            raise CredenciaisInvalidasError("E-mail ou senha incorretos.")
        return usuario

    def cadastrar(self, nome: str, email: str, senha: str, perfil: Perfil) -> Usuario:
        if self._usuarios.buscar_por_email(email):
            raise RegraDeNegocioError("Já existe um usuário com este e-mail.")
        usuario = Usuario(nome, email, perfil)
        usuario.definir_senha(senha)
        return self._usuarios.salvar(usuario)

    def buscar(self, usuario_id: int) -> Usuario | None:
        return self._usuarios.buscar_por_id(usuario_id)
