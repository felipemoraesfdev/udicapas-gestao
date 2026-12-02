"""US07 — Cadastro de clientes e histórico de compras."""
from __future__ import annotations

from app.domain.cliente import Cliente
from app.domain.excecoes import NaoEncontradoError
from app.domain.venda import Venda
from app.repositories.base import RepositorioClientes


class ClienteService:
    def __init__(self, clientes: RepositorioClientes) -> None:
        self._clientes = clientes

    def cadastrar(self, dados: dict) -> Cliente:
        return self._clientes.salvar(self._montar(dados))

    def editar(self, cliente_id: int, dados: dict) -> Cliente:
        self.obter(cliente_id)
        cliente = self._montar(dados)
        cliente.id = cliente_id
        return self._clientes.salvar(cliente)

    def obter(self, cliente_id: int) -> Cliente:
        cliente = self._clientes.buscar_por_id(cliente_id)
        if cliente is None:
            raise NaoEncontradoError("Cliente não encontrado.")
        return cliente

    def listar(self, termo: str = "") -> list[Cliente]:
        termo = (termo or "").lower().strip()
        clientes = self._clientes.listar()
        if termo:
            clientes = [c for c in clientes if termo in c.nome.lower() or termo in (c.telefone or "")]
        return clientes

    def historico(self, cliente_id: int) -> list[Venda]:
        return self._clientes.historico_compras(cliente_id)

    @staticmethod
    def _montar(dados: dict) -> Cliente:
        return Cliente(
            nome=dados.get("nome", ""),
            telefone=(dados.get("telefone") or "").strip(),
            email=(dados.get("email") or "").strip(),
            observacoes=(dados.get("observacoes") or "").strip(),
        )
