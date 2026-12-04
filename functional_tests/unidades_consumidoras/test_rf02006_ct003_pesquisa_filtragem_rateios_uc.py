"""ID do Cenário: CT003
Título: CT003 — Pesquisa, filtros e rateios de UC
Objetivo: Combinar busca textual, cooperado e status e mostrar somente rateios da UC selecionada.
Requisitos Oficiais: RF02006, RF02007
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

@pytest.mark.ct003
def test_filtros_combinados_e_historico_de_rateios(browser,base_url):
    page=BrowserPage(browser,base_url)
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: seeds incluem UCs ativas para C1 e C2.
    # 1 - Pesquisar por texto e combinar filtros. [RN1]
    page.open("/unidades-consumidoras/")
    page.fill("pesquisa","Rua Ivete")
    page.select("filtro-status","Ativo")
    page.select("filtro-cooperado","C2")
    page.click("consultar")
    assert page.first_record().get_attribute("data-testid")=="registro-UC2"
    # 2 - Abrir detalhe e conferir rateio isolado.
    enter_detail(page)
    history=page.visible("historico").text
    assert "Usina Sol II" in history and "'usina': 'Usina Sol I'," not in history
    # ---------------------------------------------------------------
    # 🟠 [A1] - FLUXO ALTERNATIVO (busca sem correspondência)
    page.open("/unidades-consumidoras/?q=UC+Inexistente")
    assert page.visible("sem-registros").is_displayed()
    # ---------------------------------------------------------------
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (nenhum resultado)
    # ---------------------------------------------------------------
    # 🟣 [RN1] - REGRA DE NEGÓCIO (filtros podem ser combinados)
    # ---------------------------------------------------------------
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # C2 Nadja Nóbrega, UC-200400, Rua Ivete; rateio Usina Sol II 40%.
