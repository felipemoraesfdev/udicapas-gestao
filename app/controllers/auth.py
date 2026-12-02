"""Controller de autenticação (US01)."""
from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from app.domain.excecoes import CredenciaisInvalidasError

from .comum import servicos

bp = Blueprint("auth", __name__)


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        try:
            usuario = servicos().auth.autenticar(request.form.get("email"), request.form.get("senha"))
        except CredenciaisInvalidasError as e:
            flash(str(e), "erro")
            return render_template("auth/login.html", email=request.form.get("email", "")), 401
        session.clear()
        session["usuario_id"] = usuario.id
        return redirect(url_for("dashboard.inicio"))
    return render_template("auth/login.html")


@bp.route("/logout")
def logout():
    session.clear()
    flash("Você saiu do sistema.", "ok")
    return redirect(url_for("auth.login"))
