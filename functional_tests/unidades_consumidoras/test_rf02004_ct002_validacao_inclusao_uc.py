"""ID do Cenário: CT002
Título: CT002 — Validação de inclusão de UC
Objetivo: Bloquear obrigatórios vazios, cooperado inativo e conta duplicada; aceitar múltiplas UCs por cooperado ativo.
Requisitos Oficiais: RF02004
Atores: Gestor / Operador de Cadastro
Autor: Jairo Costa da Cunha Junior
"""
from pathlib import Path
import json
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from functional_tests.support import BrowserPage, enter_detail, fill_form

@pytest.mark.ct002
def test_validacoes_de_inclusao_uc(browser, base_url, data_dir):
    page=BrowserPage(browser,base_url)
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: C1 ativo, C3 inativo e conta UC-100239 já cadastrada.
    # 1 - Submeter formulário sem endereço. [E1]
    page.open("/unidades-consumidoras/novo")
    fill_form(page,{"nome":"UC Parque","codigo_conta":"UC-8821","endereco":"","cooperado_id":"C1"})
    assert page.visible("erro-campo-endereco").is_displayed()
    assert page.visible("campo-endereco").get_attribute("aria-invalid")=="true"
    rows=json.loads((data_dir/"unidades_consumidoras.json").read_text(encoding="utf-8"))
    assert all(row["codigo_conta"]!="UC-8821" for row in rows)
    # 2 - Bloquear cooperado inativo. [A1]
    page.open("/unidades-consumidoras/novo")
    fill_form(page,{"nome":"UC Parque","codigo_conta":"UC-8822","endereco":"Rua A","cooperado_id":"C3"})
    assert page.visible("erro-campo-cooperado_id").is_displayed()
    # 3 - Bloquear conta duplicada. [RN1]
    page.open("/unidades-consumidoras/novo")
    fill_form(page,{"nome":"Duplicada","codigo_conta":"UC-100239","endereco":"Rua B","cooperado_id":"C1"})
    assert page.visible("erro-campo-codigo_conta").is_displayed()
    # 4 - Permitir mais de uma UC para cooperado ativo.
    page.open("/unidades-consumidoras/novo")
    fill_form(page,{"nome":"UC Anexo","codigo_conta":"UC-8823","endereco":"Rua C","cooperado_id":"C1"})
    assert page.visible("aviso-sucesso").is_displayed()
    # ---------------------------------------------------------------
    # 🟠 [A1] - FLUXO ALTERNATIVO (cooperado inativo)
    # ---------------------------------------------------------------
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (campo obrigatório vazio e conta duplicada)
    # ---------------------------------------------------------------
    # 🟣 [RN1] - REGRA DE NEGÓCIO (um responsável por UC; reutilização permitida)
    # ---------------------------------------------------------------
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # UC Parque, UC-8821, UC-8822, UC-8823; C1 ativo e C3 inativo.
