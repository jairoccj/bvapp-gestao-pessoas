"""Autor: Jairo Costa da Cunha Junior | Módulo: storage CT001–CT012 | Requisitos: RF02004–RF02009, RF1.8, RF02017"""
import json
import os
import pytest
from app.storage.json_repository import JsonRepository

@pytest.mark.unit
def test_arquivo_ausente_retorna_lista_vazia(tmp_path):
    assert JsonRepository(tmp_path / "dados.json").load() == []

@pytest.mark.unit
def test_serializa_utf8_sem_escape_ascii(tmp_path):
    path = tmp_path / "dados.json"
    repo = JsonRepository(path)
    repo.save([{"nome": "Operação São João"}])
    assert path.exists(), "save deve criar o arquivo JSON"
    assert b"Opera\xc3\xa7\xc3\xa3o S\xc3\xa3o Jo\xc3\xa3o" in path.read_bytes()
    assert json.loads(path.read_text(encoding="utf-8"))[0]["nome"] == "Operação São João"

@pytest.mark.unit
def test_escrita_substitui_arquivo_atomically(tmp_path, monkeypatch):
    path = tmp_path / "dados.json"
    repo = JsonRepository(path)
    chamadas = []
    original = os.replace
    def observar(origem, destino):
        chamadas.append((origem, destino))
        return original(origem, destino)
    monkeypatch.setattr(os, "replace", observar)
    repo.save([{"id": "1"}])
    assert len(chamadas) == 1
    assert chamadas[0][1] == path
    assert json.loads(path.read_text(encoding="utf-8")) == [{"id": "1"}]

@pytest.mark.unit
def test_json_invalido_levanta_erro_claro(tmp_path):
    path = tmp_path / "dados.json"
    path.write_text("{ inválido", encoding="utf-8")
    with pytest.raises(ValueError, match="JSON inválido"):
        JsonRepository(path).load()
