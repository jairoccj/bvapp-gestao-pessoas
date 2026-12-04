"""ID do Cenário: CT006
Título: CT006 — Validação de CNPJ de operadora
Objetivo: Bloquear campos obrigatórios vazios e duplicidade de CNPJ normalizado.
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

@pytest.mark.ct006
def test_validacao_de_operadora(browser,base_url,data_dir):
    page=BrowserPage(browser,base_url)
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: Neoenergia Borborema já está cadastrada.
    # 1 - Rejeitar o CNPJ duplicado apesar da formatação diferente. [RN1]
    page.open("/operadoras-energia/novo")
    fill_form(page,{"razao_social":"Outra Energia","cnpj":"08823555000110","telefone":"83999990000","email":"x@energia.com","endereco":"Rua Duplicada"})
    assert page.visible("erro-campo-cnpj").is_displayed()
    # 2 - Rejeitar e-mail obrigatório vazio. [E1]
    page.open("/operadoras-energia/novo")
    fill_form(page,{"razao_social":"Outra Energia","cnpj":"45.555.666/0001-88","telefone":"83999990000","email":"","endereco":"Rua Teste"})
    assert page.visible("campo-email").get_attribute("aria-invalid")=="true"
    rows=json.loads((data_dir/"operadoras_energia.json").read_text(encoding="utf-8"))
    assert all(row["cnpj"]!="45.555.666/0001-88" for row in rows)
    # ---------------------------------------------------------------
    # 🟠 [A1] - FLUXO ALTERNATIVO (edição preserva o próprio CNPJ)
    # ---------------------------------------------------------------
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (obrigatório vazio)
    # ---------------------------------------------------------------
    # 🟣 [RN1] - REGRA DE NEGÓCIO (normalização dos dígitos do CNPJ)
    # ---------------------------------------------------------------
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # Neoenergia 08.823.555/0001-10; novo CNPJ 45.555.666/0001-88.
