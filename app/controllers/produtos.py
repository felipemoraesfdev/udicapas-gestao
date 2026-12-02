"""Controller de produtos (US02 cadastro, US03 busca/filtro)."""
from flask import Blueprint, flash, jsonify, redirect, render_template, request, url_for

from app.domain.excecoes import RegraDeNegocioError
from app.domain.produto import Categoria

from .comum import login_obrigatorio, servicos, somente_gerente

bp = Blueprint("produtos", __name__, url_prefix="/produtos")


@bp.route("/")
@login_obrigatorio
def listar():
    termo = request.args.get("q", "")
    categoria = request.args.get("categoria") or None
    disponiveis = request.args.get("disponiveis") == "1"
    produtos = servicos().produtos.buscar(termo, categoria, disponiveis)
    return render_template("produtos/lista.html", produtos=produtos, termo=termo, categoria=categoria,
                           disponiveis=disponiveis, categorias=list(Categoria))


@bp.route("/api/busca")
@login_obrigatorio
def api_busca():
    """Usado pela tela de nova venda (busca dinâmica em JavaScript)."""
    produtos = servicos().produtos.buscar(request.args.get("q", ""), somente_disponiveis=True)
    return jsonify([
        {"id": p.id, "nome": p.nome, "modelo": p.modelo_compativel, "categoria": p.categoria.value,
         "preco": p.preco_venda, "estoque": p.quantidade, "sku": p.sku}
        for p in produtos[:12]
    ])


@bp.route("/novo", methods=["GET", "POST"])
@somente_gerente
def novo():
    if request.method == "POST":
        try:
            produto = servicos().produtos.cadastrar(request.form)
            quantidade_inicial = int(request.form.get("quantidade_inicial") or 0)
            if quantidade_inicial > 0:  # entrada inicial fica registrada no histórico
                servicos().estoque.registrar_entrada(produto.id, quantidade_inicial, "Estoque inicial")
        except (RegraDeNegocioError, ValueError) as e:
            flash(_mensagem(e), "erro")
            return render_template("produtos/form.html", dados=request.form, categorias=list(Categoria)), 400
        flash(f"Produto “{produto.nome}” cadastrado com sucesso!", "ok")
        return redirect(url_for("produtos.listar"))
    return render_template("produtos/form.html", dados={}, categorias=list(Categoria))


@bp.route("/<int:produto_id>/editar", methods=["GET", "POST"])
@somente_gerente
def editar(produto_id: int):
    s = servicos()
    if request.method == "POST":
        try:
            produto = s.produtos.editar(produto_id, request.form)
        except (RegraDeNegocioError, ValueError) as e:
            flash(_mensagem(e), "erro")
            return render_template("produtos/form.html", dados=request.form, produto_id=produto_id,
                                   categorias=list(Categoria)), 400
        flash(f"Produto “{produto.nome}” atualizado.", "ok")
        return redirect(url_for("produtos.listar"))
    p = s.produtos.obter(produto_id)
    dados = {"nome": p.nome, "categoria": p.categoria.value, "modelo_compativel": p.modelo_compativel,
             "sku": p.sku, "preco_custo": p.preco_custo, "preco_venda": p.preco_venda,
             "estoque_minimo": p.estoque_minimo}
    return render_template("produtos/form.html", dados=dados, produto_id=produto_id, quantidade=p.quantidade,
                           categorias=list(Categoria))


@bp.route("/<int:produto_id>/remover", methods=["POST"])
@somente_gerente
def remover(produto_id: int):
    servicos().produtos.remover(produto_id)
    flash("Produto removido do catálogo.", "ok")
    return redirect(url_for("produtos.listar"))


def _mensagem(e: Exception) -> str:
    return str(e) if isinstance(e, RegraDeNegocioError) else "Verifique os valores numéricos informados."
