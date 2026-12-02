"""Controller de clientes (US07)."""
from flask import Blueprint, flash, redirect, render_template, request, url_for

from app.domain.excecoes import RegraDeNegocioError

from .comum import login_obrigatorio, servicos

bp = Blueprint("clientes", __name__, url_prefix="/clientes")


@bp.route("/")
@login_obrigatorio
def listar():
    termo = request.args.get("q", "")
    return render_template("clientes/lista.html", clientes=servicos().clientes.listar(termo), termo=termo)


@bp.route("/novo", methods=["GET", "POST"])
@login_obrigatorio
def novo():
    if request.method == "POST":
        try:
            cliente = servicos().clientes.cadastrar(request.form)
        except RegraDeNegocioError as e:
            flash(str(e), "erro")
            return render_template("clientes/form.html", dados=request.form), 400
        flash(f"Cliente “{cliente.nome}” cadastrado!", "ok")
        return redirect(url_for("clientes.detalhe", cliente_id=cliente.id))
    return render_template("clientes/form.html", dados={})


@bp.route("/<int:cliente_id>")
@login_obrigatorio
def detalhe(cliente_id: int):
    s = servicos()
    cliente = s.clientes.obter(cliente_id)
    compras = s.clientes.historico(cliente_id)
    return render_template("clientes/detalhe.html", cliente=cliente, compras=compras,
                           total_gasto=round(sum(v.total for v in compras), 2))


@bp.route("/<int:cliente_id>/editar", methods=["GET", "POST"])
@login_obrigatorio
def editar(cliente_id: int):
    s = servicos()
    if request.method == "POST":
        try:
            s.clientes.editar(cliente_id, request.form)
        except RegraDeNegocioError as e:
            flash(str(e), "erro")
            return render_template("clientes/form.html", dados=request.form, cliente_id=cliente_id), 400
        flash("Cliente atualizado.", "ok")
        return redirect(url_for("clientes.detalhe", cliente_id=cliente_id))
    c = s.clientes.obter(cliente_id)
    return render_template("clientes/form.html", cliente_id=cliente_id,
                           dados={"nome": c.nome, "telefone": c.telefone, "email": c.email,
                                  "observacoes": c.observacoes})
