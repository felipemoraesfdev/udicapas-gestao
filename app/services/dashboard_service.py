"""US08 — Painel (dashboard) de vendas para o gerente."""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import date, timedelta

from app.repositories.base import RepositorioProdutos, RepositorioVendas


@dataclass
class ResumoDashboard:
    vendas_hoje: int
    faturamento_hoje: float
    faturamento_30d: float
    ticket_medio_30d: float
    qtd_vendas_30d: int
    vendas_por_dia: list[tuple[str, float]]       # últimos 7 dias
    mais_vendidos: list[tuple[str, int]]          # top 5 dos últimos 30 dias (nome, qtd)
    faturamento_por_pagamento: list[tuple[str, float]]


class DashboardService:
    def __init__(self, vendas: RepositorioVendas, produtos: RepositorioProdutos) -> None:
        self._vendas = vendas
        self._produtos = produtos

    def resumo(self, hoje: date | None = None) -> ResumoDashboard:
        hoje = hoje or date.today()
        vendas_30d = self._vendas.listar(hoje - timedelta(days=29), hoje)
        vendas_7d = self._vendas.listar(hoje - timedelta(days=6), hoje)
        vendas_hoje = [v for v in vendas_7d if v.data.date() == hoje]

        por_dia = defaultdict(float)
        for v in vendas_7d:
            por_dia[v.data.date()] += v.total
        serie = [((hoje - timedelta(days=d)).strftime("%d/%m"), round(por_dia[hoje - timedelta(days=d)], 2))
                 for d in range(6, -1, -1)]

        contagem = Counter()
        pagamento = defaultdict(float)
        for v in vendas_30d:
            pagamento[v.forma_pagamento.descricao.split(" (")[0]] += v.total
            for i in v.itens:
                contagem[i.nome_produto] += i.quantidade

        fat_30d = round(sum(v.total for v in vendas_30d), 2)
        return ResumoDashboard(
            vendas_hoje=len(vendas_hoje),
            faturamento_hoje=round(sum(v.total for v in vendas_hoje), 2),
            faturamento_30d=fat_30d,
            ticket_medio_30d=round(fat_30d / len(vendas_30d), 2) if vendas_30d else 0.0,
            qtd_vendas_30d=len(vendas_30d),
            vendas_por_dia=serie,
            mais_vendidos=contagem.most_common(5),
            faturamento_por_pagamento=sorted(((k, round(val, 2)) for k, val in pagamento.items()),
                                             key=lambda x: -x[1]),
        )
