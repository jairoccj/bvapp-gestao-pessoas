"""Autor: Jairo Costa da Cunha Junior | Módulo: execução local CT001–CT012 | Requisitos: RF02004–RF02009, RF1.8, RF02017"""
from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, use_reloader=False)
