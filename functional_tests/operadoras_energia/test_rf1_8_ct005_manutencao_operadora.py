'''ID do Cenário: CT005
Título: Manutenção de operadora de energia
Objetivo: Cadastrar, consultar, atualizar e inativar operadora.
Requisito Oficial: RF1.8
Ator: Gestor / Operador de Cadastro
Autor: Jairo Costa da Cunha Junior
'''
import json
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from functional_tests.support import clear_and_type, wait_visible

@pytest.mark.ct005
def test_crud_operadora(browser, base_url, data_dir):
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: disponibilizar o CNPJ original removendo-o apenas da cópia isolada de teste.
    rows = json.loads((data_dir / "operadoras_energia.json").read_text(encoding="utf-8"))
    (data_dir / "operadoras_energia.json").write_text(json.dumps([r for r in rows if r["id"] != "OE1"], ensure_ascii=False, indent=2), encoding="utf-8")
    # 1 - Abrir cadastro e preencher todos os dados da Energisa Paraíba.
    browser.get(base_url + "/operadoras-energia/novo")
    for field, value in {"razao_social":"Energisa PB Distribuidora", "cnpj":"08.823.111/0001-90", "telefone":"(83) 3218-9000", "email":"contato@energisa.com.br", "endereco":"BR 230 KM 25", "site":"https://www.energisa.com.br"}.items():
        clear_and_type(browser, f'[data-testid="campo-{field}"]', value)
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="aviso-sucesso"]')))
    # 2 - Abrir o detalhe da operadora recém-criada e confirmar dados.
    row = WebDriverWait(browser, 5).until(lambda d: next((r for r in d.find_elements(By.CSS_SELECTOR, 'tr[data-testid^="registro-"]') if "08.823.111/0001-90" in r.text), False))
    rid = row.get_attribute("data-testid").removeprefix("registro-")
    browser.find_element(By.CSS_SELECTOR, f'[data-testid="detalhe-{rid}"]').click()
    assert "Energisa PB Distribuidora" in browser.page_source
    # 3 - Alterar razão social e telefone e conferir a atualização.
    browser.find_element(By.LINK_TEXT, "Editar").click()
    clear_and_type(browser, '[data-testid="campo-razao_social"]', "Energisa Paraíba Distribuidora S.A.")
    clear_and_type(browser, '[data-testid="campo-telefone"]', "(83) 3218-9999")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, '[data-testid="detalhe-telefone"]'), "(83) 3218-9999"))
    # 🟠 [A1] - FLUXO ALTERNATIVO (inativação confirmada)
    # 4 - Inativar a operadora por confirmação do navegador e conferir auditoria.
    browser.find_element(By.CSS_SELECTOR, '[data-testid="alterar-status"]').click()
    WebDriverWait(browser, 5).until(EC.alert_is_present()).accept()
    WebDriverWait(browser, 5).until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, '[data-testid="detalhe-status"]'), "Inativo"))
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (CNPJ já utilizado é rejeitado em CT006)
    # 🟣 [RN1] - REGRA DE NEGÓCIO (CNPJ único; status e alteração auditados)
    assert "status_alterado_em" in browser.page_source and "status_alterado_por" in browser.page_source
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # 08.823.111/0001-90; Energisa PB Distribuidora → Energisa Paraíba Distribuidora S.A.; telefone final (83) 3218-9999.
