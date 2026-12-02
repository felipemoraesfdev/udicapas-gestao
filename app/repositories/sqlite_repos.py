"""Implementações SQLite dos repositórios (camada de acesso a dados)."""
from __future__ import annotations

from datetime import date, datetime, timedelta
from typing import Optional

from app.domain.cliente import Cliente
from app.domain.movimentacao import Movimentacao, TipoMovimentacao
from app.domain.pagamento import obter_forma_pagamento
from app.domain.produto import Categoria, Produto
from app.domain.usuario import Perfil, Usuario
from app.domain.venda import ItemVenda, Venda

from .base import (
    RepositorioClientes,
    RepositorioMovimentacoes,
    RepositorioProdutos,
    RepositorioUsuarios,
    RepositorioVendas,
)
from .database import Database

FORMATO_DATA = "%Y-%m-%d %H:%M:%S"


class UsuarioRepositorioSQLite(RepositorioUsuarios):
    def __init__(self, db: Database) -> None:
        self._db = db

    def _de_linha(self, r) -> Usuario:
        return Usuario(r["nome"], r["email"], Perfil(r["perfil"]), r["senha_hash"], r["id"])

    def salvar(self, u: Usuario) -> Usuario:
        if u.id is None:
            cur = self._db.executar(
                "INSERT INTO usuarios (nome, email, perfil, senha_hash) VALUES (?,?,?,?)",
                (u.nome, u.email, u.perfil.value, u.senha_hash),
            )
            u.id = cur.lastrowid
        else:
            self._db.executar(
                "UPDATE usuarios SET nome=?, email=?, perfil=?, senha_hash=? WHERE id=?",
                (u.nome, u.email, u.perfil.value, u.senha_hash, u.id),
            )
        return u

    def buscar_por_email(self, email: str) -> Optional[Usuario]:
        r = self._db.consultar_um("SELECT * FROM usuarios WHERE email=?", (email.strip().lower(),))
        return self._de_linha(r) if r else None

    def buscar_por_id(self, id_: int) -> Optional[Usuario]:
        r = self._db.consultar_um("SELECT * FROM usuarios WHERE id=?", (id_,))
        return self._de_linha(r) if r else None

    def listar(self) -> list[Usuario]:
        return [self._de_linha(r) for r in self._db.consultar("SELECT * FROM usuarios ORDER BY nome")]


class ProdutoRepositorioSQLite(RepositorioProdutos):
    def __init__(self, db: Database) -> None:
        self._db = db

    def _de_linha(self, r) -> Produto:
        return Produto(
            nome=r["nome"],
            categoria=Categoria(r["categoria"]),
            preco_custo=r["preco_custo"],
            preco_venda=r["preco_venda"],
            modelo_compativel=r["modelo_compativel"] or "",
            sku=r["sku"] or "",
            estoque_minimo=r["estoque_minimo"],
            id=r["id"],
            _quantidade=r["quantidade"],
        )

    def salvar(self, p: Produto) -> Produto:
        dados = (p.nome, p.categoria.value, p.modelo_compativel, p.sku, p.preco_custo,
                 p.preco_venda, p.quantidade, p.estoque_minimo)
        if p.id is None:
            cur = self._db.executar(
                "INSERT INTO produtos (nome, categoria, modelo_compativel, sku, preco_custo, "
                "preco_venda, quantidade, estoque_minimo) VALUES (?,?,?,?,?,?,?,?)",
                dados,
            )
            p.id = cur.lastrowid
        else:
            self._db.executar(
                "UPDATE produtos SET nome=?, categoria=?, modelo_compativel=?, sku=?, preco_custo=?, "
                "preco_venda=?, quantidade=?, estoque_minimo=? WHERE id=?",
                dados + (p.id,),
            )
        return p

    def buscar_por_id(self, id_: int) -> Optional[Produto]:
        r = self._db.consultar_um("SELECT * FROM produtos WHERE id=? AND ativo=1", (id_,))
        return self._de_linha(r) if r else None

    def listar(self) -> list[Produto]:
        linhas = self._db.consultar("SELECT * FROM produtos WHERE ativo=1 ORDER BY categoria, nome")
        return [self._de_linha(r) for r in linhas]

    def remover(self, id_: int) -> None:
        # exclusão lógica: mantém o histórico de vendas consistente
        self._db.executar("UPDATE produtos SET ativo=0 WHERE id=?", (id_,))


class ClienteRepositorioSQLite(RepositorioClientes):
    def __init__(self, db: Database, vendas: "VendaRepositorioSQLite") -> None:
        self._db = db
        self._vendas = vendas

    def _de_linha(self, r) -> Cliente:
        return Cliente(r["nome"], r["telefone"] or "", r["email"] or "", r["observacoes"] or "", r["id"])

    def salvar(self, c: Cliente) -> Cliente:
        if c.id is None:
            cur = self._db.executar(
                "INSERT INTO clientes (nome, telefone, email, observacoes) VALUES (?,?,?,?)",
                (c.nome, c.telefone, c.email, c.observacoes),
            )
            c.id = cur.lastrowid
        else:
            self._db.executar(
                "UPDATE clientes SET nome=?, telefone=?, email=?, observacoes=? WHERE id=?",
                (c.nome, c.telefone, c.email, c.observacoes, c.id),
            )
        return c

    def buscar_por_id(self, id_: int) -> Optional[Cliente]:
        r = self._db.consultar_um("SELECT * FROM clientes WHERE id=?", (id_,))
        return self._de_linha(r) if r else None

    def listar(self) -> list[Cliente]:
        return [self._de_linha(r) for r in self._db.consultar("SELECT * FROM clientes ORDER BY nome")]

    def historico_compras(self, cliente_id: int) -> list[Venda]:
        return self._vendas.listar_por_cliente(cliente_id)


class VendaRepositorioSQLite(RepositorioVendas):
    def __init__(self, db: Database) -> None:
        self._db = db

    _SELECT = (
        "SELECT v.*, u.nome AS nome_vendedor, c.nome AS nome_cliente FROM vendas v "
        "JOIN usuarios u ON u.id = v.vendedor_id LEFT JOIN clientes c ON c.id = v.cliente_id "
    )

    def _de_linha(self, r) -> Venda:
        venda = Venda(
            vendedor_id=r["vendedor_id"],
            forma_pagamento=obter_forma_pagamento(r["forma_pagamento"]),
            cliente_id=r["cliente_id"],
            data=datetime.strptime(r["data"], FORMATO_DATA),
            id=r["id"],
            nome_cliente=r["nome_cliente"] or "",
            nome_vendedor=r["nome_vendedor"] or "",
        )
        itens = self._db.consultar("SELECT * FROM itens_venda WHERE venda_id=? ORDER BY id", (venda.id,))
        venda.itens = [
            ItemVenda(i["produto_id"], i["nome_produto"], i["quantidade"], i["preco_unitario"]) for i in itens
        ]
        return venda

    def salvar(self, v: Venda) -> Venda:
        # venda + itens gravados na MESMA transação (tudo ou nada)
        with self._db.transacao() as cx:
            cur = cx.execute(
                "INSERT INTO vendas (data, vendedor_id, cliente_id, forma_pagamento, subtotal, total) "
                "VALUES (?,?,?,?,?,?)",
                (v.data.strftime(FORMATO_DATA), v.vendedor_id, v.cliente_id,
                 v.forma_pagamento.codigo, v.subtotal, v.total),
            )
            v.id = cur.lastrowid
            for i in v.itens:
                cx.execute(
                    "INSERT INTO itens_venda (venda_id, produto_id, nome_produto, quantidade, preco_unitario) "
                    "VALUES (?,?,?,?,?)",
                    (v.id, i.produto_id, i.nome_produto, i.quantidade, i.preco_unitario),
                )
        return v

    def buscar_por_id(self, id_: int) -> Optional[Venda]:
        r = self._db.consultar_um(self._SELECT + "WHERE v.id=?", (id_,))
        return self._de_linha(r) if r else None

    def listar(self, inicio: Optional[date] = None, fim: Optional[date] = None) -> list[Venda]:
        sql, params = self._SELECT + "WHERE 1=1 ", []
        if inicio:
            sql += "AND v.data >= ? "
            params.append(inicio.strftime("%Y-%m-%d 00:00:00"))
        if fim:
            sql += "AND v.data < ? "
            params.append((fim + timedelta(days=1)).strftime("%Y-%m-%d 00:00:00"))
        sql += "ORDER BY v.data DESC"
        return [self._de_linha(r) for r in self._db.consultar(sql, tuple(params))]

    def listar_por_cliente(self, cliente_id: int) -> list[Venda]:
        linhas = self._db.consultar(self._SELECT + "WHERE v.cliente_id=? ORDER BY v.data DESC", (cliente_id,))
        return [self._de_linha(r) for r in linhas]


class MovimentacaoRepositorioSQLite(RepositorioMovimentacoes):
    def __init__(self, db: Database) -> None:
        self._db = db

    def salvar(self, m: Movimentacao) -> Movimentacao:
        cur = self._db.executar(
            "INSERT INTO movimentacoes (produto_id, tipo, quantidade, observacao, data) VALUES (?,?,?,?,?)",
            (m.produto_id, m.tipo.value, m.quantidade, m.observacao, m.data.strftime(FORMATO_DATA)),
        )
        m.id = cur.lastrowid
        return m

    def listar(self, limite: int = 50) -> list[Movimentacao]:
        linhas = self._db.consultar(
            "SELECT m.*, p.nome AS nome_produto FROM movimentacoes m JOIN produtos p ON p.id = m.produto_id "
            "ORDER BY m.data DESC, m.id DESC LIMIT ?",
            (limite,),
        )
        return [
            Movimentacao(r["produto_id"], TipoMovimentacao(r["tipo"]), r["quantidade"], r["observacao"] or "",
                         datetime.strptime(r["data"], FORMATO_DATA), r["id"], r["nome_produto"])
            for r in linhas
        ]
