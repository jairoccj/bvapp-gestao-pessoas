'''ID do Cenário: CT001
Título: Gerenciamento completo de Unidades Consumidoras
Objetivo: Verificar cadastro, consulta, edição e alteração de status de uma UC.
Requisito Oficial: RF02004, RF02005, RF02008 e RF02009
Ator: Gestor de Unidades Consumidoras / Administrador do Sistema
Autor: Jairo Costa da Cunha Junior
'''
import json
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait
from functional_tests.support import clear_and_type, wait_visible

@pytest.mark.ct001
@pytest.mark.decisao_local
def test_crud_uc_com_exclusao_logica(browser, base_url, data_dir):
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: Walmeran Trindade (C1) e Nadja Nóbrega (C2) estão Ativos.
    # 1 - Acessar cadastro, informar Nome, Conta, Endereço, Cooperado e manter Status padrão Ativo.
    browser.get(base_url + "/unidades-consumidoras/novo")
    clear_and_type(browser, '[data-testid="campo-nome"]', "UC Sede Centro")
    clear_and_type(browser, '[data-testid="campo-codigo_conta"]', "UC-771239")
    clear_and_type(browser, '[data-testid="campo-endereco"]', "Rua das Trincheiras, 156")
    Select(wait_visible(browser, '[data-testid="campo-cooperado_id"]')).select_by_value("C1")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="aviso-sucesso"]')))
    # 2 - Consultar a conta recém-criada e abrir sua visualização detalhada.
    new_row = WebDriverWait(browser, 5).until(lambda d: next((r for r in d.find_elements(By.CSS_SELECTOR, 'tr[data-testid^="registro-"]') if "UC-771239" in r.text), False))
    record_id = new_row.get_attribute("data-testid").removeprefix("registro-")
    clear_and_type(browser, '[data-testid="pesquisa"]', "UC-771239")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="consultar"]').click()
    WebDriverWait(browser, 5).until(EC.url_contains("q=UC-771239"))
    browser.find_element(By.CSS_SELECTOR, f'[data-testid="detalhe-{record_id}"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="detalhe-codigo_conta"]')))
    assert "UC-771239" in browser.page_source and "Walmeran Trindade" in browser.page_source
    # 3 - Editar apelido e cooperado, mantendo Conta Contrato única e preservada.
    browser.find_element(By.LINK_TEXT, "Editar").click()
    clear_and_type(browser, '[data-testid="campo-nome"]', "UC Sede Centro Expandida")
    Select(wait_visible(browser, '[data-testid="campo-cooperado_id"]')).select_by_value("C2")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="salvar"]').click()
    WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="aviso-sucesso"]')))
    assert "UC Sede Centro Expandida" in browser.page_source and "UC-771239" in browser.page_source
    # 4 - Alterar status para Inativo mediante confirmação e conferir auditoria.
    browser.find_element(By.CSS_SELECTOR, '[data-testid="alterar-status"]').click()
    WebDriverWait(browser, 5).until(EC.alert_is_present()).accept()
    WebDriverWait(browser, 5).until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, '[data-testid="detalhe-status"]'), "Inativo"))
    assert "status_alterado_em" in browser.page_source and "status_alterado_por" in browser.page_source
    # 🟠 [A1] - FLUXO ALTERNATIVO (exclusão lógica provisória local)
    # Os requisitos não definem exclusão física; a decisão local preserva o JSON e oculta a UC.
    browser.find_element(By.CSS_SELECTOR, '[data-testid="excluir"]').click()
    WebDriverWait(browser, 5).until(EC.alert_is_present()).accept()
    WebDriverWait(browser, 5).until(lambda d: d.current_url.endswith("/unidades-consumidoras/"))
    saved = json.loads((data_dir / "unidades_consumidoras.json").read_text(encoding="utf-8"))
    assert next(row for row in saved if row["codigo_conta"] == "UC-771239")["excluido"] is True
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (campos vazios e Cooperado Inativo são verificados em CT002)
    # 🟣 [RN1] - REGRA DE NEGÓCIO (uma UC tem um responsável Ativo; cadastro/alteração são auditados)
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # UC Sede Centro → UC Sede Centro Expandida; UC-771239; Rua das Trincheiras, 156; C1 → C2.
    # Dúvida CT001: selecionar UCs inativas em rateios permanece pendente, sem regra presumida.
