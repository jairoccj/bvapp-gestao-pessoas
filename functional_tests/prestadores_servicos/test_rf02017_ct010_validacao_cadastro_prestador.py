"""ID do Cenário: CT010
Título: CT010 — Validação de cadastro de prestador
Objetivo: Impedir obrigatórios vazios e CNPJ duplicado no cadastro.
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

@pytest.mark.ct010
def test_validacao_prestador(browser,base_url,data_dir):
    page=BrowserPage(browser,base_url)
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: Solar Manutenções está cadastrada.
    # 1 - Bloquear endereço obrigatório vazio. [E1]
    page.open("/prestadores-servicos/novo")
    fill_form(page,{"cnpj":"34.567.890/0001-22","razao_social":"Novo Prestador","telefone":"83999990000","email":"novo@servico.com","endereco":"","site":"","chave_pix":""})
    assert page.visible("campo-endereco").get_attribute("aria-invalid")=="true"
    # 2 - Bloquear CNPJ repetido no cadastro. [RN1]
    page.open("/prestadores-servicos/novo")
    fill_form(page,{"cnpj":"12345678000100","razao_social":"Solar cópia","telefone":"83999990000","email":"copia@servico.com","endereco":"Rua B"})
    assert page.visible("erro-campo-cnpj").is_displayed()
    rows=json.loads((data_dir/"prestadores_servicos.json").read_text(encoding="utf-8"))
    assert len([r for r in rows if r["cnpj"]=="12.345.678/0001-00"])==1
    # ---------------------------------------------------------------
    # 🟠 [A1] - FLUXO ALTERNATIVO (site e PIX opcionais)
    # ---------------------------------------------------------------
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (obrigatório vazio)
    # ---------------------------------------------------------------
    # 🟣 [RN1] - REGRA DE NEGÓCIO (unicidade normalizada do CNPJ)
    # ---------------------------------------------------------------
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # Solar Manutenções, 12.345.678/0001-00; opcional PIX 12345678000100.
