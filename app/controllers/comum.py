"""Utilidades compartilhadas pelos controllers (DRY)."""
from __future__ import annotations

from functools import wraps

from flask import abort, current_app, g, redirect, session, url_for

from app.container import Container


def servicos() -> Container:
    return current_app.extensions["container"]


def login_obrigatorio(view):
    @wraps(view)
    def envolvida(*args, **kwargs):
        usuario_id = session.get("usuario_id")
        usuario = servicos().auth.buscar(usuario_id) if usuario_id else None
        if usuario is None:
            return redirect(url_for("auth.login"))
        g.usuario = usuario
        return view(*args, **kwargs)
    return envolvida


def somente_gerente(view):
    @wraps(view)
    @login_obrigatorio
    def envolvida(*args, **kwargs):
        if not g.usuario.eh_gerente():
            abort(403)
        return view(*args, **kwargs)
    return envolvida
