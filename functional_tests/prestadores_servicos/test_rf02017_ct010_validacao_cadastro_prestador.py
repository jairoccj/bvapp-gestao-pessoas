'''ID do Cenário: CT010
Título: Validação do cadastro de prestador
Objetivo: Recusar endereço vazio, CNPJ duplicado e campos obrigatórios ausentes.
Requisito Oficial: RF02017
Ator: Operador de Cadastro
Autor: Jairo Costa da Cunha Junior
'''
import json
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from functional_tests.support import clear_and_type, wait_visible

@pytest.mark.ct010
def test_validacoes_prestador(browser, base_url, data_dir):
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: PS1 já utiliza CNPJ 12.345.678/0001-00; capturar JSON para comparar.
    before = json.loads((data_dir / "prestadores_servicos.json").read_text(encoding="utf-8"))
    # 1 - Enviar cadastro válido exceto endereço vazio e aguardar erro de validação.
    browser.get(base_url + "/prestadores-servicos/novo")
    for field, value in {"cnpj":"99.888.777/0001-11", "razao_social":"Solar Nova LTDA", "telefone":"(83) 3333-4444", "email":"contato@solarnova.com", "endereco":"", "site":"https://solarnova.com", "chave_pix":"finance@solarnova.com"}.items(): clear_and_type(browser, f'[data-testid="campo-{field}"]', value)
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="erro-campo-endereco"]')))
    assert wait_visible(browser, '[data-testid="campo-endereco"]').get_attribute("aria-invalid") == "true"
    # 🟠 [A1] - FLUXO ALTERNATIVO (campos opcionais site e PIX)
    # 2 - Submeter novo cadastro válido com os opcionais preenchidos.
    browser.get(base_url + "/prestadores-servicos/novo")
    for field, value in {"cnpj":"99.888.777/0001-11", "razao_social":"Solar Nova LTDA", "telefone":"(83) 3333-4444", "email":"contato@solarnova.com", "endereco":"Rua Solar, 10", "site":"https://solarnova.com", "chave_pix":"finance@solarnova.com"}.items(): clear_and_type(browser, f'[data-testid="campo-{field}"]', value)
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="aviso-sucesso"]')))
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (CNPJ duplicado na inclusão)
    # 3 - Usar o CNPJ de PS1 e verificar rejeição sem sobrescrever registros existentes.
    browser.get(base_url + "/prestadores-servicos/novo")
    for field, value in {"cnpj":"12.345.678/0001-00", "razao_social":"Duplicado", "telefone":"(83) 3333-0000", "email":"dup@solar.com", "endereco":"Rua Um"}.items(): clear_and_type(browser, f'[data-testid="campo-{field}"]', value)
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="erro-campo-cnpj"]')))
    assert next(r for r in json.loads((data_dir / "prestadores_servicos.json").read_text(encoding="utf-8")) if r["id"] == "PS1")["razao_social"] == next(r for r in before if r["id"] == "PS1")["razao_social"]
    # 🟣 [RN1] - REGRA DE NEGÓCIO (CNPJ, razão, telefone, e-mail e endereço obrigatórios; site/PIX opcionais)
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # CNPJ 99.888.777/0001-11 aceito; endereço vazio e CNPJ 12.345.678/0001-00 rejeitados.
