'''ID do Cenário: CT011
Título: Pesquisa e histórico de prestador
Objetivo: Filtrar prestadores e consultar histórico de ordens de serviço.
Requisito Oficial: RF02017
Ator: Administrador / Cooperado
Autor: Jairo Costa da Cunha Junior
'''
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from functional_tests.support import clear_and_type

@pytest.mark.ct011
def test_pesquisa_historico_prestador(browser, base_url):
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: Solar Manutenções está Ativo e possui ordens de serviço vinculadas.
    # 1 - Pesquisar Solar com filtro de status Ativo e abrir seus detalhes.
    browser.get(base_url + "/prestadores-servicos/")
    clear_and_type(browser, '[data-testid="pesquisa"]', "Solar")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="filtro-status"]').send_keys("Ativo")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="consultar"]').click()
    WebDriverWait(browser, 5).until(EC.url_contains("q=Solar"))
    assert "Solar" in browser.page_source
    # 2 - Abrir resultado e verificar histórico de OS relacionada, data e estado.
    browser.find_element(By.CSS_SELECTOR, 'a[data-testid^="detalhe-"]').click()
    assert "Ordem" in browser.page_source or "OS" in browser.page_source
    # 🟠 [A1] - FLUXO ALTERNATIVO (busca pelo CNPJ)
    # 3 - Voltar à listagem e pesquisar parte do CNPJ.
    browser.get(base_url + "/prestadores-servicos/")
    clear_and_type(browser, '[data-testid="pesquisa"]', "12.345.678")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="consultar"]').click()
    WebDriverWait(browser, 5).until(EC.url_contains("q=12.345.678"))
    assert "Solar" in browser.page_source
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (prestador inexistente)
    # 4 - Pesquisar CNPJ sem correspondência; validar lista sem registros.
    clear_and_type(browser, '[data-testid="pesquisa"]', "00.000.000")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="consultar"]').click()
    WebDriverWait(browser, 5).until(EC.url_contains("q=00.000.000"))
    assert not browser.find_elements(By.CSS_SELECTOR, 'tr[data-testid^="registro-"]')
    # 🟣 [RN1] - REGRA DE NEGÓCIO (histórico reflete OS vinculadas ao prestador consultado)
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # Solar Manutenções; CNPJ 12.345.678/0001-00; termo sem resultado 00.000.000; OS vinculadas exibidas.
    # Dúvida: exibir OS de prestador inativo permanece pendente, sem regra presumida.
