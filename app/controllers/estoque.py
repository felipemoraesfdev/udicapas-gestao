"""Controller de estoque (US04 entrada de mercadorias, US06 alertas)."""
from flask import Blueprint, flash, redirect, render_template, request, url_for

from app.domain.excecoes import RegraDeNegocioError

from .comum import servicos, somente_gerente

bp = Blueprint("estoque", __name__, url_prefix="/estoque")


@bp.route("/", methods=["GET", "POST"])
@somente_gerente
def inicio():
    s = servicos()
    if request.method == "POST":
        try:
            produto = s.estoque.registrar_entrada(
                int(request.form["produto_id"]), int(request.form.get("quantidade") or 0),
                request.form.get("observacao", ""),
            )
            flash(f"Entrada registrada: “{produto.nome}” agora tem {produto.quantidade} un.", "ok")
        except (RegraDeNegocioError, ValueError, KeyError) as e:
            flash(str(e) if isinstance(e, RegraDeNegocioError) else "Selecione o produto e a quantidade.", "erro")
        return redirect(url_for("estoque.inicio", produto=request.form.get("produto_id")))
    return render_template(
        "estoque/inicio.html",
        produtos=s.produtos.buscar(),
        alertas=s.estoque.produtos_em_alerta(),
        historico=s.estoque.historico(30),
        valor_estoque=s.estoque.valor_total_em_estoque(),
        selecionado=request.args.get("produto", type=int),
    )
