"""Controller do painel inicial (US08)."""
from flask import Blueprint, render_template

from .comum import login_obrigatorio, servicos

bp = Blueprint("dashboard", __name__)


@bp.route("/")
@login_obrigatorio
def inicio():
    s = servicos()
    return render_template(
        "dashboard/inicio.html",
        resumo=s.dashboard.resumo(),
        alertas=s.estoque.produtos_em_alerta(),
        valor_estoque=s.estoque.valor_total_em_estoque(),
        ultimas_vendas=s.vendas.listar()[:5],
    )
