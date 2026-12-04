"""Autor: Jairo Costa da Cunha Junior | Módulo: Unidades Consumidoras CT001–CT004 | Requisitos: RF02004–RF02009"""
import pytest
from app.domain import unidades_consumidoras as uc

@pytest.mark.unit
@pytest.mark.ct002
def test_validacao_obrigatorios_cooperado_ativo_e_conta_unica():
    item = {"id": "U1", "nome": "UC Centro", "codigo_conta": "M-1", "endereco": "Rua A", "cooperado_id": "C1"}
    cooperados = [{"id": "C1", "status": "Ativo"}, {"id": "C2", "status": "Inativo"}]
    assert uc.validate(item, [], cooperados) == []
    assert "nome" in uc.validate({**item, "nome": " "}, [], cooperados)
    assert "cooperado_id" in uc.validate({**item, "cooperado_id": "C2"}, [], cooperados)
    assert "codigo_conta" in uc.validate(item, [item], cooperados)

@pytest.mark.unit
@pytest.mark.ct003
def test_filtros_combinados_e_rateios_isolados():
    records = [{"id": "U1", "codigo_conta": "M-1", "nome": "UC Sul", "endereco": "Rua Ivete", "status": "Ativo", "cooperado_id": "C1"}, {"id": "U2", "codigo_conta": "N-2", "nome": "UC Norte", "endereco": "Rua A", "status": "Inativo", "cooperado_id": "C2"}]
    assert [r["id"] for r in uc.filter_records(records, "ivete", "Ativo", "C1")] == ["U1"]
    assert [r["id"] for r in uc.filter_records(records, "M-1")] == ["U1"]
    rateios = [{"uc_id": "U1", "percentual": 60}, {"uc_id": "U2", "percentual": 40}]
    assert uc.history_for(rateios, "U1") == [rateios[0]]

@pytest.mark.unit
@pytest.mark.ct004
def test_auditoria_edicao_status_e_exclusao_local():
    original = {"id": "U1", "codigo_conta": "M-1", "nome": "Antes"}
    now, user = "2026-01-02T03:04:00+00:00", "gestor@bvapp.com.br"
    edited = uc.update(original, {"nome": "Depois"}, now, user)
    assert edited["codigo_conta"] == "M-1" and edited["atualizado_em"] == now and edited["atualizado_por"] == user
    changed = uc.change_status(edited, now, user)
    assert changed["status"] == "Inativo" and changed["status_alterado_por"] == user
    assert uc.soft_delete(changed, now, user)["excluido"] is True
