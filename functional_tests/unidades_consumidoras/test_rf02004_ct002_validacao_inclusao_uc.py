'''ID do Cenário: CT002
Título: Validação de campos obrigatórios e status na inclusão de UC
Objetivo: Bloquear obrigatórios vazios, Cooperado Inativo e Conta Contrato duplicada.
Requisito Oficial: RF02004
Ator: Operador de Cadastro
Autor: Jairo Costa da Cunha Junior
'''
import json
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait
from functional_tests.support import clear_and_type, wait_visible

@pytest.mark.ct002
def test_validacoes_de_inclusao_uc(browser, base_url, data_dir):
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: Carlos Eduardo (C3) está Inativo; UC-100239 já está cadastrada.
    # 1 - Abrir cadastro, preencher Nome e Conta, deixar Endereço vazio e escolher C1 Ativo.
    before = json.loads((data_dir / "unidades_consumidoras.json").read_text(encoding="utf-8"))
    browser.get(base_url + "/unidades-consumidoras/novo")
    clear_and_type(browser, '[data-testid="campo-nome"]', "UC Parque")
    clear_and_type(browser, '[data-testid="campo-codigo_conta"]', "UC-8821")
    clear_and_type(browser, '[data-testid="campo-endereco"]', "")
    Select(wait_visible(browser, '[data-testid="campo-cooperado_id"]')).select_by_value("C1")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    # 2 - Verificar bloqueio, erro visível, aria-invalid e ausência de persistência.
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="erro-campo-endereco"]')))
    assert wait_visible(browser, '[data-testid="campo-endereco"]').get_attribute("aria-invalid") == "true"
    assert json.loads((data_dir / "unidades_consumidoras.json").read_text(encoding="utf-8")) == before
    # 🟠 [A1] - FLUXO ALTERNATIVO (seleção de Cooperado Inativo)
    # 3 - Preencher todos os obrigatórios e selecionar Carlos Eduardo (C3); o sistema impede a gravação.
    browser.get(base_url + "/unidades-consumidoras/novo")
    clear_and_type(browser, '[data-testid="campo-nome"]', "UC Parque")
    clear_and_type(browser, '[data-testid="campo-codigo_conta"]', "UC-8822")
    clear_and_type(browser, '[data-testid="campo-endereco"]', "Rua do Parque, 22")
    Select(wait_visible(browser, '[data-testid="campo-cooperado_id"]')).select_by_value("C3")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="erro-campo-cooperado_id"]')))
    assert json.loads((data_dir / "unidades_consumidoras.json").read_text(encoding="utf-8")) == before
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (Conta Contrato duplicada)
    # 4 - Reutilizar UC-100239 e confirmar que a inclusão é recusada.
    browser.get(base_url + "/unidades-consumidoras/novo")
    clear_and_type(browser, '[data-testid="campo-nome"]', "UC Duplicada")
    clear_and_type(browser, '[data-testid="campo-codigo_conta"]', "UC-100239")
    clear_and_type(browser, '[data-testid="campo-endereco"]', "Rua Duplicada, 1")
    Select(wait_visible(browser, '[data-testid="campo-cooperado_id"]')).select_by_value("C1")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="erro-campo-codigo_conta"]')))
    # 5 - Permitir que C1 responda também por uma segunda UC; status novo é Ativo.
    browser.get(base_url + "/unidades-consumidoras/novo")
    clear_and_type(browser, '[data-testid="campo-nome"]', "UC Anexo")
    clear_and_type(browser, '[data-testid="campo-codigo_conta"]', "UC-8823")
    clear_and_type(browser, '[data-testid="campo-endereco"]', "Rua do Parque, 23")
    Select(wait_visible(browser, '[data-testid="campo-cooperado_id"]')).select_by_value("C1")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="aviso-sucesso"]')))
    rows = json.loads((data_dir / "unidades_consumidoras.json").read_text(encoding="utf-8"))
    assert next(row for row in rows if row["codigo_conta"] == "UC-8823")["status"] == "Ativo"
    # 🟣 [RN1] - REGRA DE NEGÓCIO (Nome, Conta, Endereço e Cooperado obrigatórios; status padrão Ativo)
    # 🟣 [RN2] - REGRA DE NEGÓCIO (Cooperado Inativo não pode ser associado; ativo pode ter várias UCs)
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # UC Parque, UC-8821/UC-8822/UC-8823; C1 Walmeran Ativo, C3 Carlos Eduardo Inativo; UC-100239 duplicada.
