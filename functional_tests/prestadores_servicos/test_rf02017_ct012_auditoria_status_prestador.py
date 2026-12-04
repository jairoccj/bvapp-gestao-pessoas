"""ID do Cenário: CT012
Título: CT012 — Auditoria e status de prestador
Objetivo: Auditar atualização cadastral e alternância Ativo/Inativo.
Requisitos Oficiais: RF02017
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

@pytest.mark.ct012
def test_atualizacao_e_status_com_auditoria(browser,base_url):
    page=BrowserPage(browser,base_url)
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: Solar Manutenções e usuário gestor@bvapp.com.br disponíveis.
    # 1 - Definir usuário ativo e alterar e-mail. [RN1]
    page.activate_user("gestor@bvapp.com.br")
    page.open("/prestadores-servicos/PS1/editar")
    page.fill("campo-email","novo_email@solarmaint.com"); page.click("salvar")
    assert "atualizado_em" in browser.page_source and "gestor@bvapp.com.br" in browser.page_source
    # 2 - Alternar status com confirmação e conferir auditoria.
    browser.find_element(By.CSS_SELECTOR,'[data-testid="alterar-status"]').click(); WebDriverWait(browser,5).until(EC.alert_is_present()).accept()
    WebDriverWait(browser,5).until(EC.text_to_be_present_in_element((By.CSS_SELECTOR,'[data-testid="detalhe-status"]'),"Inativo"))
    assert "status_alterado_em" in browser.page_source and "status_alterado_por" in browser.page_source
    # ---------------------------------------------------------------
    # 🟠 [A1] - FLUXO ALTERNATIVO (reativação)
    # ---------------------------------------------------------------
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (CNPJ pertencente a outro prestador)
    # ---------------------------------------------------------------
    # 🟣 [RN1] - REGRA DE NEGÓCIO (auditoria de edição e status)
    # ---------------------------------------------------------------
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # Solar Manutenções, novo_email@solarmaint.com, data fixa 2026-01-02, usuário gestor@bvapp.com.br.
