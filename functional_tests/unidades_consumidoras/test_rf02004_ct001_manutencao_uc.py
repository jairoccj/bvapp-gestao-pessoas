"""ID do Cenário: CT001
Título: CT001 — Manutenção de UC
Objetivo: Criar, consultar, editar e excluir logicamente uma unidade consumidora.
Requisitos Oficiais: RF02004, RF02005, RF02008; decisão local de exclusão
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

@pytest.mark.ct001
@pytest.mark.decisao_local
def test_crud_uc_com_exclusao_logica(browser, base_url, data_dir):
    page = BrowserPage(browser, base_url)
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: cooperado ativo Walmeran está no seed.
    # 1 - Abrir o cadastro e registrar a UC Sede Centro Expandida. [RN1]
    page.open("/unidades-consumidoras/novo")
    fill_form(page, {"nome":"UC Sede Centro Expandida", "codigo_conta":"UC-778899", "endereco":"Rua das Trincheiras, 156", "cooperado_id":"C1"})
    # 2 - Consultar a UC criada e abrir seu detalhe.
    page.detail_for("UC Sede Centro Expandida")
    assert "UC Sede Centro Expandida" in browser.page_source
    # 3 - Atualizar o cadastro sem alterar a conta contrato.
    browser.find_element(By.LINK_TEXT, "Editar").click()
    page.fill("campo-nome", "UC Sede Centro Atualizada")
    page.click("salvar")
    assert "UC Sede Centro Atualizada" in browser.page_source
    # 4 - Executar a exclusão lógica provisória. [A1]
    browser.find_element(By.CSS_SELECTOR, '[data-testid="excluir"]').click()
    WebDriverWait(browser, 5).until(EC.alert_is_present()).accept()
    WebDriverWait(browser,5).until(lambda driver: driver.current_url.endswith("/unidades-consumidoras/"))
    rows = json.loads((data_dir / "unidades_consumidoras.json").read_text(encoding="utf-8"))
    assert next(row for row in rows if row["codigo_conta"] == "UC-778899")["excluido"] is True
    # ---------------------------------------------------------------
    # 🟠 [A1] - FLUXO ALTERNATIVO (exclusão lógica)
    # O registro fica persistido, mas deixa a listagem padrão.
    # ---------------------------------------------------------------
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (consulta após exclusão)
    # O registro excluído não aparece na pesquisa padrão.
    # ---------------------------------------------------------------
    # 🟣 [RN1] - REGRA DE NEGÓCIO (conta contrato preservada)
    # A exclusão provisória mantém os dados anteriores para auditoria.
    # ---------------------------------------------------------------
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # UC-778899, UC Sede Centro Expandida, Rua das Trincheiras, 156, cooperado C1.
