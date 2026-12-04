"""Autor: Jairo Costa da Cunha Junior | Módulo: navegação CT001–CT012 | Requisitos: RF02004–RF02009, RF1.8, RF02017"""
from flask import Blueprint, redirect, render_template, request, session, url_for
from app.auth import DEFAULT_USER
main = Blueprint("main", __name__)

@main.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        session["active_user"] = request.form.get("usuario", DEFAULT_USER)
        return redirect(url_for("main.index"))
    return render_template("index.html", active_user=session.get("active_user", DEFAULT_USER))
