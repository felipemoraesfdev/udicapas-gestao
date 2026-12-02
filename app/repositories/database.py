"""Acesso ao banco SQLite (camada de dados).

Só esta classe sabe que o banco é SQLite; o restante do sistema
conversa com os repositórios por meio de interfaces (ver base.py).
"""
from __future__ import annotations

import sqlite3
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    perfil TEXT NOT NULL,
    senha_hash TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    categoria TEXT NOT NULL,
    modelo_compativel TEXT DEFAULT '',
    sku TEXT DEFAULT '',
    preco_custo REAL NOT NULL,
    preco_venda REAL NOT NULL,
    quantidade INTEGER NOT NULL DEFAULT 0,
    estoque_minimo INTEGER NOT NULL DEFAULT 3,
    ativo INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    telefone TEXT DEFAULT '',
    email TEXT DEFAULT '',
    observacoes TEXT DEFAULT ''
);
CREATE TABLE IF NOT EXISTS vendas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data TEXT NOT NULL,
    vendedor_id INTEGER NOT NULL REFERENCES usuarios(id),
    cliente_id INTEGER REFERENCES clientes(id),
    forma_pagamento TEXT NOT NULL,
    subtotal REAL NOT NULL,
    total REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS itens_venda (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    venda_id INTEGER NOT NULL REFERENCES vendas(id),
    produto_id INTEGER NOT NULL REFERENCES produtos(id),
    nome_produto TEXT NOT NULL,
    quantidade INTEGER NOT NULL,
    preco_unitario REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS movimentacoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    produto_id INTEGER NOT NULL REFERENCES produtos(id),
    tipo TEXT NOT NULL,
    quantidade INTEGER NOT NULL,
    observacao TEXT DEFAULT '',
    data TEXT NOT NULL
);
"""


class Database:
    def __init__(self, caminho: str | Path) -> None:
        self._caminho = str(caminho)
        if self._caminho != ":memory:":
            Path(self._caminho).parent.mkdir(parents=True, exist_ok=True)
        self._conexao = sqlite3.connect(self._caminho, check_same_thread=False)
        self._conexao.row_factory = sqlite3.Row
        self._conexao.execute("PRAGMA foreign_keys = ON")
        self._conexao.executescript(SCHEMA)
        self._conexao.commit()

    def executar(self, sql: str, params: tuple = ()) -> sqlite3.Cursor:
        cursor = self._conexao.execute(sql, params)
        self._conexao.commit()
        return cursor

    def consultar(self, sql: str, params: tuple = ()) -> list[sqlite3.Row]:
        return self._conexao.execute(sql, params).fetchall()

    def consultar_um(self, sql: str, params: tuple = ()) -> sqlite3.Row | None:
        return self._conexao.execute(sql, params).fetchone()

    def transacao(self) -> sqlite3.Connection:
        """Uso: `with db.transacao() as cx: cx.execute(...)`.
        Faz commit ao final do bloco ou rollback se ocorrer erro."""
        return self._conexao

    def fechar(self) -> None:
        self._conexao.close()
