'''ID do Cenário: CT008
Título: Inativação auditada de operadora
Objetivo: Inativar operadora com confirmação e registrar auditoria.
Requisito Oficial: RF1.8
Ator: Administrador
Autor: Jairo Costa da Cunha Junior
'''
import json
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait
from functional_tests.support import wait_visible

@pytest.mark.ct008
def test_inativacao_operadora(browser, base_url, data_dir):
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: OE1 está Ativa; sessão autenticada como jairo_admin.
    browser.get(base_url + "/")
    Select(wait_visible(browser, '[data-testid="usuario-ativo"]')).select_by_value("jairo_admin")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="usar-usuario"]').click()
    browser.get(base_url + "/operadoras-energia/OE1")
    # 1 - Acionar mudança de status e aceitar a confirmação explícita.
    browser.find_element(By.CSS_SELECTOR, '[data-testid="alterar-status"]').click()
    WebDriverWait(browser, 5).until(EC.alert_is_present()).accept()
    WebDriverWait(browser, 5).until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, '[data-testid="detalhe-status"]'), "Inativo"))
    # 2 - Conferir os metadados de auditoria persistidos no registro.
    rows = json.loads((data_dir / "operadoras_energia.json").read_text(encoding="utf-8"))
    row = next(r for r in rows if r["id"] == "OE1")
    assert row["status"] == "Inativo" and row["status_alterado_por"] == "jairo_admin" and row["status_alterado_em"]
    assert "status_alterado_em" in browser.page_source and "status_alterado_por" in browser.page_source
    # 🟠 [A1] - FLUXO ALTERNATIVO (cancelamento de confirmação permanece pendente no roteiro)
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (registro inexistente retorna 404)
    # 🟣 [RN1] - REGRA DE NEGÓCIO (alterações de status são auditadas com usuário e instante)
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # OE1 Energisa PB; status final Inativo; usuário auditor jairo_admin.
