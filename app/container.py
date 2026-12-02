"""Raiz de composição: cria os objetos e "injeta" as dependências.

É o ÚNICO lugar que conhece as classes concretas (SQLite).
Controllers e serviços só conhecem abstrações.
"""
from __future__ import annotations

from app.repositories.database import Database
from app.repositories.sqlite_repos import (
    ClienteRepositorioSQLite,
    MovimentacaoRepositorioSQLite,
    ProdutoRepositorioSQLite,
    UsuarioRepositorioSQLite,
    VendaRepositorioSQLite,
)
from app.services.auth_service import AuthService
from app.services.cliente_service import ClienteService
from app.services.dashboard_service import DashboardService
from app.services.estoque_service import EstoqueService
from app.services.produto_service import ProdutoService
from app.services.venda_service import VendaService


class Container:
    def __init__(self, caminho_banco: str) -> None:
        self.db = Database(caminho_banco)
        # repositórios
        usuarios = UsuarioRepositorioSQLite(self.db)
        produtos = ProdutoRepositorioSQLite(self.db)
        vendas = VendaRepositorioSQLite(self.db)
        clientes = ClienteRepositorioSQLite(self.db, vendas)
        movimentacoes = MovimentacaoRepositorioSQLite(self.db)
        # serviços
        self.auth = AuthService(usuarios)
        self.produtos = ProdutoService(produtos)
        self.estoque = EstoqueService(produtos, movimentacoes, self.produtos)
        self.clientes = ClienteService(clientes)
        self.vendas = VendaService(vendas, produtos, clientes, self.estoque)
        self.dashboard = DashboardService(vendas, produtos)
