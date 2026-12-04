"""Autor: Jairo Costa da Cunha Junior | Módulo: integração de rotas CT001–CT012 | Requisitos: RF02004–RF02009, RF1.8, RF02017"""
import json
import pytest


@pytest.mark.ct002
def test_uc_rejeita_endereco_vazio_sem_persistir(client, app):
    response = client.post("/unidades-consumidoras/novo", data={"nome":"UC Teste", "codigo_conta":"TESTE-1", "endereco":"", "cooperado_id":"C1"})
    assert response.status_code == 400
    assert b'aria-invalid="true"' in response.data
    rows = json.loads((app.config["DATA_DIR"] / "unidades_consumidoras.json").read_text(encoding="utf-8"))
    assert all(row["codigo_conta"] != "TESTE-1" for row in rows)


@pytest.mark.ct002
def test_uc_bloqueia_cooperado_inativo(client, app):
    response = client.post("/unidades-consumidoras/novo", data={"nome":"UC Teste", "codigo_conta":"TESTE-2", "endereco":"Rua A", "cooperado_id":"C3"})
    assert response.status_code == 400
    assert b'erro-campo-cooperado_id' in response.data


@pytest.mark.ct001
@pytest.mark.decisao_local
def test_uc_cadastro_e_exclusao_logica(client, app):
    response = client.post("/unidades-consumidoras/novo", data={"nome":"UC Nova", "codigo_conta":"UC-NOVA", "endereco":"Rua B", "cooperado_id":"C2"}, follow_redirects=True)
    assert b"Unidade consumidora cadastrada com sucesso" in response.data
    rows = json.loads((app.config["DATA_DIR"] / "unidades_consumidoras.json").read_text(encoding="utf-8"))
    created = next(row for row in rows if row["codigo_conta"] == "UC-NOVA")
    deleted = client.post(f"/unidades-consumidoras/{created['id']}/excluir", follow_redirects=True)
    assert b"UC-NOVA" not in deleted.data
    rows = json.loads((app.config["DATA_DIR"] / "unidades_consumidoras.json").read_text(encoding="utf-8"))
    assert next(row for row in rows if row["id"] == created["id"])["excluido"] is True


@pytest.mark.ct004
def test_uc_atualiza_auditoria_e_alterna_status(client, app):
    client.post("/", data={"usuario":"gestor@bvapp.com.br"})
    response = client.post("/unidades-consumidoras/UC1/editar", data={"nome":"UC Sede Alterada", "endereco":"Rua Nova", "cooperado_id":"C2"})
    assert response.status_code == 302
    client.post("/unidades-consumidoras/UC1/status")
    rows = json.loads((app.config["DATA_DIR"] / "unidades_consumidoras.json").read_text(encoding="utf-8"))
    record = next(row for row in rows if row["id"] == "UC1")
    assert record["atualizado_em"] == "2026-01-02T03:04:00+00:00"
    assert record["atualizado_por"] == "gestor@bvapp.com.br"
    assert record["status"] == "Inativo" and record["status_alterado_por"] == "gestor@bvapp.com.br"


@pytest.mark.ct006
def test_operadora_rejeita_cnpj_duplicado_formatacao_diferente(client, app):
    response = client.post("/operadoras-energia/novo", data={"razao_social":"Duplicada", "cnpj":"08823111000190", "telefone":"83999999999", "email":"d@x.com", "endereco":"Rua C"})
    assert response.status_code == 400
    assert b'erro-campo-cnpj' in response.data


@pytest.mark.ct010
def test_prestador_aceita_opcionais_e_rejeita_duplicidade(client, app):
    response = client.post("/prestadores-servicos/novo", data={"cnpj":"12.345.678/0001-00", "razao_social":"Duplicado", "telefone":"83999999999", "email":"d@x.com", "endereco":"Rua D"})
    assert response.status_code == 400
    rows = json.loads((app.config["DATA_DIR"] / "prestadores_servicos.json").read_text(encoding="utf-8"))
    assert len(rows) == 2


@pytest.mark.ct011
def test_detalhe_prestador_mostra_so_as_os_vinculadas(client):
    response = client.get("/prestadores-servicos/PS1")
    assert response.status_code == 200
    assert b"OS-2026-001" in response.data
    assert b"OS-2026-002" not in response.data

@pytest.mark.ct004
def test_edicao_uc_invalida_preserva_registro(client, app):
    response = client.post("/unidades-consumidoras/UC1/editar", data={"nome":"Alteração rejeitada", "endereco":"Rua Nova", "cooperado_id":"C3"})
    assert response.status_code == 400
    rows = json.loads((app.config["DATA_DIR"] / "unidades_consumidoras.json").read_text(encoding="utf-8"))
    record = next(row for row in rows if row["id"] == "UC1")
    assert record["nome"] == "UC Sede Centro" and record["cooperado_id"] == "C1"

@pytest.mark.ct006
def test_edicao_operadora_rejeita_cnpj_de_terceiro_e_preserva_dados(client, app):
    response = client.post("/operadoras-energia/OE1/editar", data={"razao_social":"Energisa alterada", "cnpj":"08.823.555/0001-10", "telefone":"83999990000", "email":"x@y.com", "endereco":"Rua Nova"})
    assert response.status_code == 400
    rows = json.loads((app.config["DATA_DIR"] / "operadoras_energia.json").read_text(encoding="utf-8"))
    record = next(row for row in rows if row["id"] == "OE1")
    assert record["razao_social"] == "Energisa PB Distribuidora" and record["cnpj"] == "08.823.111/0001-90"

@pytest.mark.ct010
def test_edicao_prestador_rejeita_cnpj_de_terceiro_e_preserva_dados(client, app):
    response = client.post("/prestadores-servicos/PS1/editar", data={"cnpj":"23.456.789/0001-11", "razao_social":"Solar alterado", "telefone":"83999990000", "email":"x@y.com", "endereco":"Rua Nova"})
    assert response.status_code == 400
    rows = json.loads((app.config["DATA_DIR"] / "prestadores_servicos.json").read_text(encoding="utf-8"))
    record = next(row for row in rows if row["id"] == "PS1")
    assert record["razao_social"] == "Solar Manutenções LTDA" and record["cnpj"] == "12.345.678/0001-00"
