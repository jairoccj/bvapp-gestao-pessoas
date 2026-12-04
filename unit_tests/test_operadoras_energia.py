"""Autor: Jairo Costa da Cunha Junior | Módulo: Operadoras CT005–CT008 | Requisito: RF1.8"""
import pytest
from app.domain import operadoras_energia as oe

@pytest.mark.unit
@pytest.mark.ct006
def test_cnpj_normalizado_unico_e_obrigatorios():
    row = {"cnpj": "08.823.111/0001-90", "razao_social": "Energisa PB", "telefone": "83999990000", "email": "a@b.com", "endereco": "Rua A"}
    assert oe.validate(row, []) == []
    assert "cnpj" in oe.validate(row, [{**row, "cnpj": "08823111000190"}])
    assert "email" in oe.validate({**row, "email": " "}, [])

@pytest.mark.unit
@pytest.mark.ct007
def test_pesquisa_por_nome_cnpj_status_e_auditoria_status():
    rows = [{"id": "1", "razao_social": "Energisa PB", "cnpj": "08.823.111/0001-90", "status": "Ativo"}, {"id": "2", "razao_social": "Neoenergia", "cnpj": "08.823.555/0001-10", "status": "Inativo"}]
    assert [r["id"] for r in oe.filter_records(rows, "energisa", "Ativo")] == ["1"]
    changed = oe.change_status(rows[0], "2026-01-02T03:04:00+00:00", "admin@bvapp.com.br")
    assert changed["status"] == "Inativo" and changed["status_alterado_em"]
