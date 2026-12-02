"""Dados iniciais de demonstração (criados só se o banco estiver vazio)."""
from __future__ import annotations

import random
from datetime import datetime, timedelta

from app.container import Container
from app.domain.usuario import Perfil

PRODUTOS = [
    # nome, categoria, modelo, sku, custo, venda, qtd, minimo
    ("Capinha Anti-impacto Transparente", "Capinha", "iPhone 15", "CAP-IP15-TR", 12.0, 39.90, 18, 5),
    ("Capinha Silicone Aveludada Lilás", "Capinha", "iPhone 13", "CAP-IP13-LI", 10.0, 34.90, 4, 5),
    ("Capinha MagSafe Fosca Preta", "Capinha", "iPhone 15 Pro", "CAP-IP15P-MS", 22.0, 69.90, 9, 4),
    ("Capinha Carteira Couro Sintético", "Capinha", "Galaxy A54", "CAP-A54-CT", 15.0, 49.90, 7, 3),
    ("Capinha Anti-impacto Transparente", "Capinha", "Galaxy S23", "CAP-S23-TR", 11.0, 39.90, 2, 4),
    ("Capinha Silicone Colorida", "Capinha", "Redmi Note 13", "CAP-RN13-CO", 8.0, 29.90, 12, 4),
    ("Película 3D Vidro Temperado", "Película", "iPhone 15", "PEL-IP15-3D", 4.0, 29.90, 25, 8),
    ("Película Privacidade", "Película", "iPhone 13", "PEL-IP13-PR", 6.0, 39.90, 6, 5),
    ("Película Cerâmica Flexível", "Película", "Galaxy A54", "PEL-A54-CE", 3.5, 24.90, 3, 6),
    ("Smartwatch D20 Pro", "Smartwatch", "Universal", "SW-D20P", 45.0, 119.90, 5, 2),
    ("Smartwatch HW16 44mm", "Smartwatch", "Universal", "SW-HW16", 70.0, 189.90, 1, 2),
    ("Pulseira Silicone Sport 44mm", "Acessório", "Apple Watch", "ACS-PUL-44", 7.0, 29.90, 14, 4),
    ("Carregador Turbo USB-C 20W", "Carregador / Cabo", "Universal", "CAR-20W-C", 18.0, 59.90, 10, 4),
    ("Cabo USB-C para Lightning 1m", "Carregador / Cabo", "iPhone", "CAB-C-LIG", 9.0, 34.90, 16, 5),
    ("Fone Bluetooth TWS i12", "Fone de ouvido", "Universal", "FON-I12", 20.0, 59.90, 8, 3),
    ("Suporte Veicular Magnético", "Acessório", "Universal", "ACS-SUP-MAG", 9.0, 32.90, 0, 2),
]

CLIENTES = [
    ("Ana Beatriz Souza", "34991234567", "ana.souza@email.com", "Prefere cores claras"),
    ("Carlos Henrique Lima", "34988776655", "", "Cliente de smartwatch"),
    ("Juliana Martins", "34999887766", "ju.martins@email.com", ""),
    ("Pedro Augusto Rocha", "3432104567", "", "Compra para a empresa"),
]


def popular_se_vazio(c: Container, com_vendas: bool = True) -> None:
    if c.auth.buscar(1) is not None:
        return
    gerente = c.auth.cadastrar("Gerente UdiCapas", "gerente@udicapas.com", "udicapas123", Perfil.GERENTE)
    vendedor = c.auth.cadastrar("Vendedor Balcão", "vendedor@udicapas.com", "udicapas123", Perfil.VENDEDOR)

    produtos = []
    for nome, cat, modelo, sku, custo, venda, _qtd, minimo in PRODUTOS:
        produtos.append(c.produtos.cadastrar({
            "nome": nome, "categoria": cat, "modelo_compativel": modelo, "sku": sku,
            "preco_custo": custo, "preco_venda": venda, "estoque_minimo": minimo,
        }))
    for nome, tel, email, obs in CLIENTES:
        c.clientes.cadastrar({"nome": nome, "telefone": tel, "email": email, "observacoes": obs})

    plano = _planejar_vendas(len(produtos)) if com_vendas else []
    vendidos = [0] * len(produtos)
    for _, _, _, itens, _ in plano:
        for idx in itens:
            vendidos[idx] += 1

    # entrada inicial = estoque desejado hoje + o que será vendido no histórico
    inicio = (datetime.now() - timedelta(days=31)).replace(hour=8, minute=30, second=0)
    for idx, (p, linha) in enumerate(zip(produtos, PRODUTOS)):
        total = linha[6] + vendidos[idx]
        if total:
            c.estoque.registrar_entrada(p.id, total, "Estoque inicial")
    c.db.executar("UPDATE movimentacoes SET data=? WHERE observacao='Estoque inicial'",
                  (inicio.strftime("%Y-%m-%d %H:%M:%S"),))

    clientes = c.clientes.listar()
    for quando, vendedor_idx, cliente_idx, itens, forma in plano:
        venda = c.vendas.registrar(
            [gerente.id, vendedor.id][vendedor_idx],
            [{"produto_id": produtos[i].id, "quantidade": 1} for i in itens],
            forma, clientes[cliente_idx].id if cliente_idx is not None else None,
        )
        # "volta no tempo" a data da venda (somente para os dados de exemplo)
        texto = quando.strftime("%Y-%m-%d %H:%M:%S")
        c.db.executar("UPDATE vendas SET data=? WHERE id=?", (texto, venda.id))
        c.db.executar("UPDATE movimentacoes SET data=? WHERE observacao=?", (texto, f"Venda #{venda.id}"))


def _planejar_vendas(qtd_produtos: int):
    """Gera (de forma determinística) as vendas dos últimos 30 dias."""
    rnd = random.Random(42)
    agora = datetime.now()
    vendaveis = [i for i, linha in enumerate(PRODUTOS)]
    formas = ["PIX", "PIX", "DINHEIRO", "DEBITO", "CREDITO"]
    plano = []
    for dias_atras in range(29, -1, -1):
        for _ in range(rnd.randint(1, 4)):
            quando = (agora - timedelta(days=dias_atras)).replace(
                hour=rnd.randint(9, 18), minute=rnd.randint(0, 59), second=0, microsecond=0)
            quando = min(quando, agora - timedelta(minutes=rnd.randint(5, 120)))  # nunca no futuro
            itens = rnd.sample(vendaveis, k=rnd.randint(1, 2))
            cliente = rnd.choice([None, None, 0, 1, 2, 3])
            plano.append((quando, rnd.randint(0, 1), cliente, itens, rnd.choice(formas)))
    plano.sort(key=lambda x: x[0])
    return plano
