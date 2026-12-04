'''ID do Cenário: CT006
Título: Validação de cadastro e CNPJ de operadora
Objetivo: Rejeitar obrigatórios vazios e CNPJ duplicado também na edição.
Requisito Oficial: RF1.8
Ator: Operador de Cadastro
Autor: Jairo Costa da Cunha Junior
'''
import json
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from functional_tests.support import clear_and_type, wait_visible

@pytest.mark.ct006
def test_validacao_de_operadora(browser, base_url, data_dir):
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: CNPJ 08.823.555/0001-10 pertence à Neoenergia Borborema.
    before = json.loads((data_dir / "operadoras_energia.json").read_text(encoding="utf-8"))
    # 1 - Enviar CNPJ duplicado com formatação diferente e verificar validação.
    browser.get(base_url + "/operadoras-energia/novo")
    for field, value in {"razao_social":"Outra Energia", "cnpj":"08823555000110", "telefone":"(83) 99999-0000", "email":"x@energia.com", "endereco":"Rua Duplicada"}.items(): clear_and_type(browser, f'[data-testid="campo-{field}"]', value)
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="erro-campo-cnpj"]')))
    # 🟠 [A1] - FLUXO ALTERNATIVO (CNPJ próprio em edição)
    # 2 - Abrir OE2 e manter seu próprio CNPJ, que não deve ser tratado como duplicidade.
    browser.get(base_url + "/operadoras-energia/OE2/editar")
    clear_and_type(browser, '[data-testid="campo-razao_social"]', "Neoenergia Borborema")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="aviso-sucesso"]')))
    after_edit = json.loads((data_dir / "operadoras_energia.json").read_text(encoding="utf-8"))
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (e-mail obrigatório vazio)
    # 3 - Tentar outro cadastro sem e-mail e conferir campo inválido e não persistência.
    browser.get(base_url + "/operadoras-energia/novo")
    for field, value in {"razao_social":"Outra Energia", "cnpj":"45.555.666/0001-88", "telefone":"(83) 99999-0000", "email":"", "endereco":"Rua Teste"}.items(): clear_and_type(browser, f'[data-testid="campo-{field}"]', value)
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="erro-campo-email"]')))
    assert wait_visible(browser, '[data-testid="campo-email"]').get_attribute("aria-invalid") == "true"
    assert json.loads((data_dir / "operadoras_energia.json").read_text(encoding="utf-8")) == after_edit
    # 🟣 [RN1] - REGRA DE NEGÓCIO (CNPJ normalizado é único; campos obrigatórios)
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # CNPJ duplicado 08.823.555/0001-10; CNPJ válido não salvo 45.555.666/0001-88.
