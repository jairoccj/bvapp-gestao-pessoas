"""ID do Cenário: CT007
Título: CT007 — Pesquisa e filtro de operadoras
Objetivo: Pesquisar por razão social ou CNPJ e combinar status.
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

@pytest.mark.ct007
def test_pesquisa_e_filtro_operadora(browser,base_url):
    page=BrowserPage(browser,base_url)
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: operadoras ativas e inativas existem na base.
    # 1 - Pesquisar por razão social e status Ativo. [RN1]
    page.open("/operadoras-energia/?q=Energisa&status=Ativo")
    assert page.first_record().get_attribute("data-testid")=="registro-OE1"
    # 2 - Pesquisar por trecho do CNPJ.
    page.open("/operadoras-energia/?q=08.823.111")
    assert "Energisa PB" in browser.page_source
    # ---------------------------------------------------------------
    # 🟠 [A1] - FLUXO ALTERNATIVO (pesquisa por CNPJ)
    # ---------------------------------------------------------------
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (nenhuma correspondência)
    page.open("/operadoras-energia/?q=CNPJ+inexistente")
    assert page.visible("sem-registros").is_displayed()
    # ---------------------------------------------------------------
    # 🟣 [RN1] - REGRA DE NEGÓCIO (colunas de listagem)
    # ---------------------------------------------------------------
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # Energisa PB, 08.823.111/0001-90, telefone (83) 3218-0000, status Ativo.
