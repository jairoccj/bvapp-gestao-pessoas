"""ID do Cenário: CT009
Título: CT009 — Manutenção de prestador
Objetivo: Criar, consultar, atualizar e excluir logicamente prestador com site e chave PIX.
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

@pytest.mark.ct009
@pytest.mark.decisao_local
def test_crud_prestador_com_opcionais(browser,base_url):
    page=BrowserPage(browser,base_url)
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: CNPJ 34.567.890/0001-22 livre.
    # 1 - Criar prestador com dados obrigatórios e opcionais.
    page.open("/prestadores-servicos/novo")
    fill_form(page,{"cnpj":"34.567.890/0001-22","razao_social":"Manutenção Sertão LTDA","telefone":"(83) 3333-4444","email":"contato@sertao.com.br","endereco":"Rua do Sol, 80","site":"https://sertao.com.br","chave_pix":"financeiro@sertao.com.br"})
    page.detail_for("Manutenção Sertão LTDA")
    assert "financeiro@sertao.com.br" in browser.page_source
    # 2 - Atualizar e excluir logicamente. [A1]
    browser.find_element(By.LINK_TEXT,"Editar").click(); page.fill("campo-razao_social","Manutenção Sertão e Engenharia LTDA"); page.click("salvar")
    assert "Manutenção Sertão e Engenharia LTDA" in browser.page_source
    browser.find_element(By.CSS_SELECTOR,'[data-testid="excluir"]').click(); WebDriverWait(browser,5).until(EC.alert_is_present()).accept()
    # ---------------------------------------------------------------
    # 🟠 [A1] - FLUXO ALTERNATIVO (opcionais preenchidos)
    # ---------------------------------------------------------------
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (registro ausente da listagem depois de excluir)
    # ---------------------------------------------------------------
    # 🟣 [RN1] - REGRA DE NEGÓCIO (exclusão lógica provisória)
    # ---------------------------------------------------------------
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # Manutenção Sertão, CNPJ 34.567.890/0001-22, PIX financeiro@sertao.com.br.
