"""Interfaces (contratos) dos repositórios.

Princípio "Prefira interfaces a classes" (Inversão de Dependências):
os serviços recebem um RepositorioProdutos, e não um
ProdutoRepositorioSQLite. Assim é possível trocar o banco (ou usar
um repositório em memória nos testes) sem alterar os serviços.

Princípio da Segregação de Interfaces: cada repositório tem uma interface
pequena e específica para a sua entidade.
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import date
from typing import Optional

from app.domain.cliente import Cliente
from app.domain.movimentacao import Movimentacao
from app.domain.produto import Produto
from app.domain.usuario import Usuario
from app.domain.venda import Venda


class RepositorioUsuarios(ABC):
    @abstractmethod
    def salvar(self, usuario: Usuario) -> Usuario: ...

    @abstractmethod
    def buscar_por_email(self, email: str) -> Optional[Usuario]: ...

    @abstractmethod
    def buscar_por_id(self, id_: int) -> Optional[Usuario]: ...

    @abstractmethod
    def listar(self) -> list[Usuario]: ...


class RepositorioProdutos(ABC):
    @abstractmethod
    def salvar(self, produto: Produto) -> Produto: ...

    @abstractmethod
    def buscar_por_id(self, id_: int) -> Optional[Produto]: ...

    @abstractmethod
    def listar(self) -> list[Produto]: ...

    @abstractmethod
    def remover(self, id_: int) -> None: ...


class RepositorioClientes(ABC):
    @abstractmethod
    def salvar(self, cliente: Cliente) -> Cliente: ...

    @abstractmethod
    def buscar_por_id(self, id_: int) -> Optional[Cliente]: ...

    @abstractmethod
    def listar(self) -> list[Cliente]: ...

    @abstractmethod
    def historico_compras(self, cliente_id: int) -> list[Venda]: ...


class RepositorioVendas(ABC):
    @abstractmethod
    def salvar(self, venda: Venda) -> Venda: ...

    @abstractmethod
    def buscar_por_id(self, id_: int) -> Optional[Venda]: ...

    @abstractmethod
    def listar(self, inicio: Optional[date] = None, fim: Optional[date] = None) -> list[Venda]: ...


class RepositorioMovimentacoes(ABC):
    @abstractmethod
    def salvar(self, mov: Movimentacao) -> Movimentacao: ...

    @abstractmethod
    def listar(self, limite: int = 50) -> list[Movimentacao]: ...
