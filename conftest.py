"""Autor: Jairo Costa da Cunha Junior | Módulo: infraestrutura CT001–CT012 | Requisitos: RF02004–RF02009, RF1.8, RF02017"""
from datetime import datetime, timezone
from threading import Thread
from werkzeug.serving import make_server
import pytest

@pytest.fixture
def clock():
    return lambda: datetime(2026, 1, 2, 3, 4, tzinfo=timezone.utc)

@pytest.fixture
def data_dir(tmp_path):
    return tmp_path

@pytest.fixture
def app(data_dir, clock):
    from app import create_app
    return create_app(data_dir=data_dir, clock=clock)

@pytest.fixture
def client(app):
    return app.test_client()
