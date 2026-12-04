"""Autor: Jairo Costa da Cunha Junior | Módulo: Prestadores CT009–CT012 | Requisito: RF02017"""
import pytest
from app.domain import prestadores_servicos as ps

@pytest.mark.unit
@pytest.mark.ct010
def test_campos_obrigatorios_e_cnpj_duplicado():
    row = {"cnpj": "12.345.678/0001-00", "razao_social": "Solar", "telefone": "83999990000", "email": "a@b.com", "endereco": "Av Brasil"}
    assert ps.validate(row, []) == []
    assert "cnpj" in ps.validate(row, [row])
    assert "endereco" in ps.validate({**row, "endereco": ""}, [])

@pytest.mark.unit
@pytest.mark.ct011
def test_pesquisa_por_nome_cnpj_status_e_historico_os_isolado():
    rows = [{"id": "P1", "razao_social": "Solar Manutenções", "cnpj": "12.345.678/0001-00", "status": "Ativo"}, {"id": "P2", "razao_social": "Elétrica", "cnpj": "11.111.111/0001-11", "status": "Inativo"}]
    assert [r["id"] for r in ps.filter_records(rows, "solar", "Ativo")] == ["P1"]
    orders = [{"prestador_id": "P1", "numero": "OS-1"}, {"prestador_id": "P2", "numero": "OS-2"}]
    assert ps.history_for(orders, "P1") == [orders[0]]

@pytest.mark.unit
@pytest.mark.ct012
def test_auditoria_edicao_status_e_exclusao_local():
    original = {"id": "P1", "cnpj": "12.345.678/0001-00", "razao_social": "Solar"}
    now, user = "2026-01-02T03:04:00+00:00", "gestor@bvapp.com.br"
    edited = ps.update(original, {"email": "novo@solar.com"}, now, user)
    assert edited["email"] == "novo@solar.com" and edited["atualizado_por"] == user
    changed = ps.change_status(edited, now, user)
    assert changed["status_alterado_por"] == user
    assert ps.soft_delete(changed, now, user)["excluido"] is True
