"""Exceções de domínio (regras de negócio)."""


class RegraDeNegocioError(Exception):
    """Erro de validação/regra de negócio, com mensagem amigável ao usuário."""


class EstoqueInsuficienteError(RegraDeNegocioError):
    """Tentativa de vender/remover mais itens do que existem em estoque."""


class CredenciaisInvalidasError(RegraDeNegocioError):
    """E-mail ou senha incorretos."""


class NaoEncontradoError(RegraDeNegocioError):
    """Registro não encontrado."""
