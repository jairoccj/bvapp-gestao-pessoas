"""Autor: Jairo Costa da Cunha Junior | Módulo: sessão e auditoria CT001–CT012 | Requisitos: RF02008, RF02009, RF1.8, RF02017"""
from flask import session

DEFAULT_USER = "admin@bvapp.com.br"


def active_user():
    return session.get("active_user", DEFAULT_USER)
