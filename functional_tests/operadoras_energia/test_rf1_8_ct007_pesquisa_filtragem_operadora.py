'''ID do Cenário: CT007
Título: Pesquisa e filtragem de operadoras
Objetivo: Pesquisar por razão social, CNPJ e status e validar lista vazia.
Requisito Oficial: RF1.8
Ator: Administrador / Cooperado
Autor: Jairo Costa da Cunha Junior
'''
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from functional_tests.support import clear_and_type

@pytest.mark.ct007
def test_pesquisa_filtragem_operadoras(browser, base_url):
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: Energisa PB Distribuidora está Ativa e possui CNPJ conhecido.
    # 1 - Combinar razão social Energisa e status Ativo e executar consulta.
    browser.get(base_url + "/operadoras-energia/")
    clear_and_type(browser, '[data-testid="pesquisa"]', "Energisa")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="filtro-status"]').send_keys("Ativo")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="consultar"]').click()
    WebDriverWait(browser, 5).until(EC.url_contains("q=Energisa"))
    assert "Energisa" in browser.page_source and "Ativo" in browser.page_source
    # 2 - Pesquisar por substring do CNPJ.
    clear_and_type(browser, '[data-testid="pesquisa"]', "08.823.111")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="consultar"]').click()
    WebDriverWait(browser, 5).until(EC.url_contains("q=08.823.111"))
    assert "Energisa" in browser.page_source
    # 🟠 [A1] - FLUXO ALTERNATIVO (pesquisa sem correspondência)
    # 3 - Consultar termo inexistente e validar resultado vazio.
    clear_and_type(browser, '[data-testid="pesquisa"]', "Operadora Inexistente")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="consultar"]').click()
    WebDriverWait(browser, 5).until(EC.url_contains("q=Operadora"))
    assert "Nenhum registro" in browser.page_source or not browser.find_elements(By.CSS_SELECTOR, 'tr[data-testid^="registro-"]')
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (consulta sem resultados)
    # A lista vazia deve permanecer utilizável e sem erro de servidor.
    # 🟣 [RN1] - REGRA DE NEGÓCIO (colunas apresentam razão social, CNPJ, contato e status)
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # Energisa; CNPJ 08.823.111/0001-90; status Ativo; termo inexistente Operadora Inexistente.
