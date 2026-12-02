"""Fábrica da aplicação Flask (camada de apresentação / MVC Web)."""
from __future__ import annotations

import os
from pathlib import Path

from flask import Flask, flash, redirect, render_template, request, url_for

from app.container import Container
from app.domain.excecoes import RegraDeNegocioError


def create_app(caminho_banco: str | None = None, popular: bool = True) -> Flask:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("UDICAPAS_SECRET", "udicapas-dev-secret-troque-em-producao")
    banco = caminho_banco or os.environ.get(
        "UDICAPAS_DB", str(Path(__file__).resolve().parent.parent / "instance" / "udicapas.db")
    )
    container = Container(banco)
    app.extensions["container"] = container

    if popular:
        from app.seed import popular_se_vazio
        popular_se_vazio(container)

    from app.controllers import auth, clientes, dashboard, estoque, produtos, vendas
    for bp in (auth.bp, dashboard.bp, produtos.bp, estoque.bp, vendas.bp, clientes.bp):
        app.register_blueprint(bp)

    @app.errorhandler(RegraDeNegocioError)
    def regra_violada(erro: RegraDeNegocioError):
        flash(str(erro), "erro")
        return redirect(request.referrer or url_for("dashboard.inicio"))

    @app.errorhandler(404)
    def nao_encontrado(_):
        return render_template("erro.html", mensagem="Página não encontrada."), 404

    @app.errorhandler(403)
    def proibido(_):
        return render_template("erro.html", mensagem="Esta área é exclusiva do gerente."), 403

    @app.context_processor
    def dados_globais():
        from flask import g
        if getattr(g, "usuario", None) is not None and g.usuario.eh_gerente():
            return {"qtd_alertas": len(container.estoque.produtos_em_alerta())}
        return {"qtd_alertas": 0}

    @app.template_filter("brl")
    def brl(valor) -> str:
        texto = f"{float(valor or 0):,.2f}"
        return "R$ " + texto.replace(",", "X").replace(".", ",").replace("X", ".")

    @app.template_filter("datahora")
    def datahora(d) -> str:
        return d.strftime("%d/%m/%Y %H:%M") if d else ""

    return app
