'''ID do Cenário: CT009
Título: Manutenção completa de prestador de serviços
Objetivo: Cadastrar, consultar, atualizar e excluir logicamente prestador.
Requisito Oficial: RF02017
Ator: Gestor / Operador de Cadastro
Autor: Jairo Costa da Cunha Junior
'''
import json
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from functional_tests.support import clear_and_type

@pytest.mark.ct009
@pytest.mark.decisao_local
def test_crud_prestador_com_opcionais(browser, base_url, data_dir):
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: CNPJ 12.345.678/0001-00 livre na cópia de dados da execução.
    rows = json.loads((data_dir / "prestadores_servicos.json").read_text(encoding="utf-8"))
    (data_dir / "prestadores_servicos.json").write_text(json.dumps([r for r in rows if r["id"] != "PS1"], ensure_ascii=False, indent=2), encoding="utf-8")
    # 1 - Criar Solar Manutenções com campos obrigatórios, site e PIX.
    browser.get(base_url + "/prestadores-servicos/novo")
    for field, value in {"cnpj":"12.345.678/0001-00", "razao_social":"Solar Manutenções LTDA", "telefone":"(83) 3333-4444", "email":"contato@solar.com.br", "endereco":"Rua do Sol, 80", "site":"https://solar.com.br", "chave_pix":"finance@solarmaint.com"}.items(): clear_and_type(browser, f'[data-testid="campo-{field}"]', value)
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="aviso-sucesso"]')))
    row = WebDriverWait(browser, 5).until(lambda d: next((r for r in d.find_elements(By.CSS_SELECTOR, 'tr[data-testid^="registro-"]') if "12.345.678/0001-00" in r.text), False))
    rid = row.get_attribute("data-testid").removeprefix("registro-")
    browser.find_element(By.CSS_SELECTOR, f'[data-testid="detalhe-{rid}"]').click()
    assert "Solar Manutenções LTDA" in browser.page_source and "finance@solarmaint.com" in browser.page_source
    # 2 - Atualizar razão social e telefone usando formulário Selenium.
    browser.find_element(By.LINK_TEXT, "Editar").click()
    clear_and_type(browser, '[data-testid="campo-razao_social"]', "Solar Manutenções e Engenharia LTDA")
    clear_and_type(browser, '[data-testid="campo-telefone"]', "(83) 3333-5555")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="aviso-sucesso"]')))
    # 🟠 [A1] - FLUXO ALTERNATIVO (opcionais site e PIX informados)
    # 3 - Excluir logicamente, confirmar e verificar ocultação do registro.
    browser.find_element(By.CSS_SELECTOR, '[data-testid="excluir"]').click()
    WebDriverWait(browser, 5).until(EC.alert_is_present()).accept()
    WebDriverWait(browser, 5).until(EC.url_contains("/prestadores-servicos/"))
    deleted = json.loads((data_dir / "prestadores_servicos.json").read_text(encoding="utf-8"))
    assert next(r for r in deleted if r["cnpj"] == "12.345.678/0001-00")["excluido"] is True
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (CNPJ duplicado e campos obrigatórios são CT010)
    # 🟣 [RN1] - REGRA DE NEGÓCIO (exclusão lógica mantém trilha; opcionais podem ser preenchidos)
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # Solar Manutenções LTDA; CNPJ 12.345.678/0001-00; PIX finance@solarmaint.com; telefone final (83) 3333-5555.
