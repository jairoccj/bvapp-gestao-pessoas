"""ID do Cenário: CT008
Título: CT008 — Alteração de status de operadora
Objetivo: Alternar status e conferir trilha de auditoria sem remover o cadastro.
Requisitos Oficiais: RF1.8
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

@pytest.mark.ct008
def test_inativacao_reativacao_e_auditoria_operadora(browser,base_url):
    page=BrowserPage(browser,base_url)
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: usuário jairo_admin e operadora Energisa ativa.
    # 1 - Selecionar usuário e abrir detalhe.
    page.activate_user("jairo_admin")
    page.open("/operadoras-energia/OE1")
    # 2 - Inativar com confirmação e conferir os dados de auditoria. [RN1]
    browser.find_element(By.CSS_SELECTOR,'[data-testid="alterar-status"]').click()
    WebDriverWait(browser,5).until(EC.alert_is_present()).accept()
    WebDriverWait(browser,5).until(EC.text_to_be_present_in_element((By.CSS_SELECTOR,'[data-testid="detalhe-status"]'),"Inativo"))
    assert "status_alterado_em" in browser.page_source and "jairo_admin" in browser.page_source
    # ---------------------------------------------------------------
    # 🟠 [A1] - FLUXO ALTERNATIVO (reativação)
    browser.find_element(By.CSS_SELECTOR,'[data-testid="alterar-status"]').click()
    WebDriverWait(browser,5).until(EC.alert_is_present()).accept()
    WebDriverWait(browser,5).until(EC.text_to_be_present_in_element((By.CSS_SELECTOR,'[data-testid="detalhe-status"]'),"Ativo"))
    # ---------------------------------------------------------------
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (registro inexistente)
    # ---------------------------------------------------------------
    # 🟣 [RN1] - REGRA DE NEGÓCIO (preservar todos os dados da operadora)
    # ---------------------------------------------------------------
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # Energisa PB Distribuidora, jairo_admin, instante determinístico 2026-01-02T03:04:00+00:00.
