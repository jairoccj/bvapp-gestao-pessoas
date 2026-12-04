'''ID do Cenário: CT004
Título: Atualização validada e auditoria de UC
Objetivo: Validar edição, restrições por cooperado e auditoria de status.
Requisito Oficial: RF02008 e RF02009
Ator: Gestor de Cadastro
Autor: Jairo Costa da Cunha Junior
'''
import json
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait
from functional_tests.support import clear_and_type, wait_visible

@pytest.mark.ct004
def test_edicao_validacoes_e_auditoria_uc(browser, base_url, data_dir):
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: UC Sul-2004 (UC2), cooperado C2 e usuário jairo_gestor existem.
    # 1 - Autenticar como gestor e abrir a edição da UC2.
    browser.get(base_url + "/")
    Select(wait_visible(browser, '[data-testid="usuario-ativo"]')).select_by_value("jairo_gestor")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="usar-usuario"]').click()
    WebDriverWait(browser, 5).until(EC.url_to_be(base_url + "/"))
    browser.get(base_url + "/unidades-consumidoras/UC2")
    browser.find_element(By.LINK_TEXT, "Editar").click()
    # 2 - Recusar endereço vazio e preservar os dados persistidos.
    before = json.loads((data_dir / "unidades_consumidoras.json").read_text(encoding="utf-8"))
    clear_and_type(browser, '[data-testid="campo-endereco"]', "")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="erro-campo-endereco"]')))
    assert json.loads((data_dir / "unidades_consumidoras.json").read_text(encoding="utf-8")) == before
    # 🟠 [A1] - FLUXO ALTERNATIVO (Cooperado Inativo)
    # 3 - C3 não pode assumir a UC; validar erro e ausência de alteração.
    Select(wait_visible(browser, '[data-testid="campo-cooperado_id"]')).select_by_value("C3")
    clear_and_type(browser, '[data-testid="campo-endereco"]', "Avenida Epitácio Pessoa, 1200")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="erro-campo-cooperado_id"]')))
    assert json.loads((data_dir / "unidades_consumidoras.json").read_text(encoding="utf-8")) == before
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (dados obrigatórios inválidos)
    # As duas tentativas inválidas acima permanecem sem persistência.
    # 🟣 [RN1] - REGRA DE NEGÓCIO (auditoria de alteração de status)
    # 4 - Salvar endereço válido associado a C2 e conferir data/usuário de atualização.
    Select(wait_visible(browser, '[data-testid="campo-cooperado_id"]')).select_by_value("C2")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="aviso-sucesso"]')))
    assert "Avenida Epitácio Pessoa, 1200" in browser.page_source
    # 5 - Alterar status com confirmação e conferir os metadados de auditoria.
    browser.find_element(By.CSS_SELECTOR, '[data-testid="alterar-status"]').click()
    WebDriverWait(browser, 5).until(EC.alert_is_present()).accept()
    WebDriverWait(browser, 5).until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, '[data-testid="detalhe-status"]'), "Inativo"))
    assert "status_alterado_em" in browser.page_source and "status_alterado_por" in browser.page_source
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # UC2/UC Sul-2004; C2 válido, C3 inativo; endereço Avenida Epitácio Pessoa, 1200.
