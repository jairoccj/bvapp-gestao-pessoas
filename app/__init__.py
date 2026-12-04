"""Autor: Jairo Costa da Cunha Junior | Módulo: aplicação CT001–CT012 | Requisitos: RF02004–RF02009, RF1.8, RF02017"""
import shutil
from pathlib import Path
from flask import Flask
from app.routes.main import main
from app.clock import Clock
from app.routes.unidades_consumidoras import bp as unidades_bp
from app.routes.operadoras_energia import bp as operadoras_bp
from app.routes.prestadores_servicos import bp as prestadores_bp


def create_app(data_dir=None, clock=None):
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "bvapp-local-demo"
    target = Path(data_dir) if data_dir else Path(__file__).resolve().parent.parent / "data" / "runtime"
    target.mkdir(parents=True, exist_ok=True)
    seeds = Path(__file__).resolve().parent.parent / "data" / "seed"
    for seed in seeds.glob("*.json") if seeds.exists() else ():
        destination = target / seed.name
        if not destination.exists():
            shutil.copyfile(seed, destination)
    app.config["DATA_DIR"] = target
    app.config["CLOCK"] = clock or Clock().now
    app.register_blueprint(main)
    app.register_blueprint(unidades_bp, url_prefix="/unidades-consumidoras")
    app.register_blueprint(operadoras_bp, url_prefix="/operadoras-energia")
    app.register_blueprint(prestadores_bp, url_prefix="/prestadores-servicos")
    return app
