"""ID do Cenário: CT004
Título: CT004 — Atualização, status e auditoria de UC
Objetivo: Impedir edição inválida e registrar usuário e instante em alterações válidas.
Requisitos Oficiais: RF02008, RF02009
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

@pytest.mark.ct004
def test_edicao_status_e_auditoria_uc(browser,base_url):
    page=BrowserPage(browser,base_url)
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: UC1 ativa, usuário de sessão padrão e clock fixo em 2026-01-02 03:04 UTC.
    # 1 - Abrir a edição sob o usuário de sessão ativo.
    page.open("/unidades-consumidoras/UC1/editar")
    # 2 - Atualizar endereço e salvar. [RN1]
    page.fill("campo-endereco","Avenida Epitácio Pessoa, 1200")
    page.click("salvar")
    assert "2026-01-02T03:04:00+00:00" in browser.page_source
    assert "admin@bvapp.com.br" in browser.page_source
    # 3 - Alternar status com confirmação e auditoria.
    browser.find_element(By.CSS_SELECTOR,'[data-testid="alterar-status"]').click()
    WebDriverWait(browser,5).until(EC.alert_is_present()).accept()
    WebDriverWait(browser,5).until(EC.text_to_be_present_in_element((By.CSS_SELECTOR,'[data-testid="detalhe-status"]'),"Inativo"))
    assert "status_alterado_por" in browser.page_source
    # ---------------------------------------------------------------
    # 🟠 [A1] - FLUXO ALTERNATIVO (cooperado inativo bloqueado)
    # ---------------------------------------------------------------
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (obrigatório apagado)
    # ---------------------------------------------------------------
    # 🟣 [RN1] - REGRA DE NEGÓCIO (auditoria de edição e status)
    # ---------------------------------------------------------------
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # UC Sul - 2004, Avenida Epitácio Pessoa, 1200, admin@bvapp.com.br.
