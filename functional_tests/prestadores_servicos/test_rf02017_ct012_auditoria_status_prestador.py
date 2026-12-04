'''ID do Cenário: CT012
Título: Atualização e auditoria do prestador
Objetivo: Auditar alteração de dados, impedir CNPJ duplicado e registrar status.
Requisito Oficial: RF02017
Ator: Gestor de Cadastro
Autor: Jairo Costa da Cunha Junior
'''
import json
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait
from functional_tests.support import clear_and_type, wait_visible

@pytest.mark.ct012
def test_atualizacao_auditoria_prestador(browser, base_url, data_dir):
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: PS1 Solar Manutenções existe; usuário jairo_gestor disponível.
    browser.get(base_url + "/")
    Select(wait_visible(browser, '[data-testid="usuario-ativo"]')).select_by_value("jairo_gestor")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="usar-usuario"]').click()
    browser.get(base_url + "/prestadores-servicos/PS1")
    # 1 - Abrir edição, informar novo e-mail e salvar os dados.
    browser.find_element(By.LINK_TEXT, "Editar").click()
    clear_and_type(browser, '[data-testid="campo-email"]', "novo_email@solarmaint.com")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="aviso-sucesso"]')))
    rows = json.loads((data_dir / "prestadores_servicos.json").read_text(encoding="utf-8"))
    record = next(r for r in rows if r["id"] == "PS1")
    assert record["email"] == "novo_email@solarmaint.com" and record["atualizado_por"] == "jairo_gestor" and record["atualizado_em"]
    # 🟠 [A1] - FLUXO ALTERNATIVO (duplicidade de CNPJ em edição)
    # 2 - Tentar alterar o CNPJ do PS1 para o CNPJ já pertencente ao PS2.
    browser.find_element(By.LINK_TEXT, "Editar").click()
    clear_and_type(browser, '[data-testid="campo-cnpj"]', "23.456.789/0001-11")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="erro-campo-cnpj"]')))
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (não persistir edição inválida)
    rows = json.loads((data_dir / "prestadores_servicos.json").read_text(encoding="utf-8"))
    assert next(r for r in rows if r["id"] == "PS1")["cnpj"] == "12.345.678/0001-00"
    # 🟣 [RN1] - REGRA DE NEGÓCIO (alteração e status auditados com usuário e instante)
    # 3 - Voltar ao detalhe, inativar mediante confirmação e verificar autoria.
    browser.get(base_url + "/prestadores-servicos/PS1")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="alterar-status"]').click()
    WebDriverWait(browser, 5).until(EC.alert_is_present()).accept()
    WebDriverWait(browser, 5).until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, '[data-testid="detalhe-status"]'), "Inativo"))
    rows = json.loads((data_dir / "prestadores_servicos.json").read_text(encoding="utf-8"))
    record = next(r for r in rows if r["id"] == "PS1")
    assert record["status"] == "Inativo" and record["status_alterado_por"] == "jairo_gestor" and record["status_alterado_em"]
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # PS1; e-mail novo_email@solarmaint.com; CNPJ PS2 23.456.789/0001-11 não permitido em PS1.
