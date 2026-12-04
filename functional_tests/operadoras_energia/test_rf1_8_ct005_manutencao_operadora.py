"""ID do Cenário: CT005
Título: CT005 — Manutenção de operadora
Objetivo: Criar, consultar, atualizar e excluir logicamente operadora.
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

@pytest.mark.ct005
@pytest.mark.decisao_local
def test_crud_operadora(browser,base_url):
    page=BrowserPage(browser,base_url)
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: CNPJ 44.555.666/0001-77 disponível.
    # 1 - Criar e consultar a operadora.
    page.open("/operadoras-energia/novo")
    fill_form(page,{"razao_social":"Luz Paraíba S.A.","cnpj":"44.555.666/0001-77","telefone":"(83) 3218-9000","email":"contato@luzpb.com.br","endereco":"BR 230 KM 14","site":"https://luzpb.com.br"})
    page.detail_for("Luz Paraíba S.A.")
    assert "Luz Paraíba S.A." in browser.page_source
    # 2 - Atualizar telefone e manter dados no registro.
    browser.find_element(By.LINK_TEXT,"Editar").click()
    page.fill("campo-telefone","(83) 3218-9999"); page.click("salvar")
    WebDriverWait(browser,5).until(EC.text_to_be_present_in_element((By.CSS_SELECTOR,'[data-testid="detalhe-telefone"]'),"(83) 3218-9999"))
    assert "(83) 3218-9999" in browser.page_source
    # 3 - Excluir logicamente. [A1]
    browser.find_element(By.CSS_SELECTOR,'[data-testid="excluir"]').click()
    WebDriverWait(browser,5).until(EC.alert_is_present()).accept()
    # ---------------------------------------------------------------
    # 🟠 [A1] - FLUXO ALTERNATIVO (exclusão lógica provisória)
    # ---------------------------------------------------------------
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (detalhe ausente após exclusão)
    # ---------------------------------------------------------------
    # 🟣 [RN1] - REGRA DE NEGÓCIO (CNPJ exclusivo)
    # ---------------------------------------------------------------
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # Luz Paraíba S.A., 44.555.666/0001-77, (83) 3218-9000.
