"""ID do Cenário: CT011
Título: CT011 — Pesquisa e histórico de OS
Objetivo: Filtrar prestadores e exibir somente Ordens de Serviço vinculadas.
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

@pytest.mark.ct011
def test_pesquisa_status_e_historico_os(browser,base_url):
    page=BrowserPage(browser,base_url)
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: Solar ativa e Elétrica Nordeste inativa.
    # 1 - Pesquisar prestador ativo pelo nome.
    page.open("/prestadores-servicos/?q=Solar&status=Ativo")
    assert page.first_record().get_attribute("data-testid")=="registro-PS1"
    # 2 - Consultar detalhe e histórico de OS vinculadas. [RN1]
    enter_detail(page)
    history=page.visible("historico").text
    assert "OS-2026-001" in history and "OS-2026-002" not in history
    # ---------------------------------------------------------------
    # 🟠 [A1] - FLUXO ALTERNATIVO (pesquisa por CNPJ)
    page.open("/prestadores-servicos/?q=12.345.678")
    assert "Solar Manutenções" in browser.page_source
    # ---------------------------------------------------------------
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (sem resultados)
    # ---------------------------------------------------------------
    # 🟣 [RN1] - REGRA DE NEGÓCIO (histórico vinculado por prestador_id)
    # ---------------------------------------------------------------
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # Prestador PS1, OS-2026-001 concluída; OS-2026-002 pertence a PS2.
