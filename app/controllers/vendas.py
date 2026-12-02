"""Controller de vendas (US05 registrar venda, US09 comprovante)."""
import json
from datetime import date

from flask import Blueprint, flash, g, redirect, render_template, request, url_for

from app.domain.excecoes import RegraDeNegocioError
from app.domain.pagamento import FORMAS_PAGAMENTO

from .comum import login_obrigatorio, servicos

bp = Blueprint("vendas", __name__, url_prefix="/vendas")


@bp.route("/")
@login_obrigatorio
def listar():
    inicio = _data(request.args.get("inicio"))
    fim = _data(request.args.get("fim"))
    vendas = servicos().vendas.listar(inicio, fim)
    total = round(sum(v.total for v in vendas), 2)
    return render_template("vendas/lista.html", vendas=vendas, total=total,
                           inicio=request.args.get("inicio", ""), fim=request.args.get("fim", ""))


@bp.route("/nova", methods=["GET", "POST"])
@login_obrigatorio
def nova():
    s = servicos()
    if request.method == "POST":
        try:
            itens = json.loads(request.form.get("itens") or "[]")
            cliente_id = request.form.get("cliente_id", type=int)
            venda = s.vendas.registrar(g.usuario.id, itens, request.form.get("forma_pagamento", "PIX"), cliente_id)
        except RegraDeNegocioError as e:
            flash(str(e), "erro")
            return redirect(url_for("vendas.nova"))
        flash(f"Venda #{venda.id} registrada! Total {venda.total:.2f}".replace(".", ","), "ok")
        return redirect(url_for("vendas.comprovante", venda_id=venda.id))
    return render_template("vendas/nova.html", clientes=s.clientes.listar(), formas=FORMAS_PAGAMENTO.values())


@bp.route("/<int:venda_id>/comprovante")
@login_obrigatorio
def comprovante(venda_id: int):
    return render_template("vendas/comprovante.html", venda=servicos().vendas.obter(venda_id))


def _data(texto):
    try:
        return date.fromisoformat(texto) if texto else None
    except ValueError:
        return None
