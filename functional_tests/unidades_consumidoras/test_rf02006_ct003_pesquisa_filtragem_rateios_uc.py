'''ID do Cenário: CT003
Título: Pesquisa e filtragem combinada de unidades consumidoras
Objetivo: Pesquisar por texto, combinar Cooperado/Status e isolar o histórico de rateios.
Requisito Oficial: RF02006 e RF02007
Ator: Administrador / Cooperado
Autor: Jairo Costa da Cunha Junior
'''
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait
from functional_tests.support import clear_and_type, wait_visible

@pytest.mark.ct003
def test_pesquisa_filtragem_e_rateios_uc(browser, base_url):
    # 🟢 [FP] - FLUXO PRINCIPAL
    # Pré-condição: UCs ativas e inativas com cooperados distintos e rateios associados.
    # 1 - Abrir Consulta e combinar Cooperado Nadja Nóbrega e Status Ativo.
    browser.get(base_url + "/unidades-consumidoras/")
    Select(wait_visible(browser, '[data-testid="filtro-cooperado"]')).select_by_value("C2")
    Select(wait_visible(browser, '[data-testid="filtro-status"]')).select_by_value("Ativo")
    browser.find_element(By.CSS_SELECTOR, '[data-testid="consultar"]').click()
    WebDriverWait(browser, 5).until(EC.url_contains("cooperado_id=C2"))
    rows = browser.find_elements(By.CSS_SELECTOR, 'tr[data-testid^="registro-"]')
    assert [row.get_attribute("data-testid") for row in rows] == ["registro-UC2"]
    # 2 - Verificar colunas Código, Nome, Endereço, Cooperado e Status.
    for column in ("Código da conta", "Nome / apelido", "Endereço", "Cooperado responsável", "Status"):
        assert column in browser.page_source
    # 3 - Abrir detalhe UC2 e garantir que o histórico não mistura dados de UC1.
    browser.find_element(By.CSS_SELECTOR, '[data-testid="detalhe-UC2"]').click()
    history = wait_visible(browser, '[data-testid="historico"]').text
    assert "Usina Sol II" in history and "40" in history
    assert "usina: Usina Sol I ·" not in history
    # 🟠 [A1] - FLUXO ALTERNATIVO (pesquisa parcial por endereço ou nome)
    # 4 - Pesquisar Rua Ivete e conferir a UC correspondente na grade.
    browser.get(base_url + "/unidades-consumidoras/?q=Rua+Ivete")
    assert browser.find_element(By.CSS_SELECTOR, '[data-testid="registro-UC2"]').is_displayed()
    # 🔴 [E1] - FLUXO DE EXCEÇÃO (nenhum registro encontrado)
    # 5 - Pesquisar UC Inexistente e mostrar a mensagem para lista vazia.
    browser.get(base_url + "/unidades-consumidoras/?q=UC+Inexistente")
    assert wait_visible(browser, '[data-testid="sem-registros"]').is_displayed()
    # 🟣 [RN1] - REGRA DE NEGÓCIO (busca por nome/endereço; filtros combináveis por cooperado/status)
    # 🟣 [RN2] - REGRA DE NEGÓCIO (histórico de rateios exclusivo à UC detalhada)
    # 🔵 [DADOS] - DADOS E RESULTADOS ESPERADOS
    # Nadja Nóbrega, UC-200400, Rua Ivete de Oliveira Cardoso, 18; Usina Sol II 40%; busca UC Inexistente.
    # Dúvida de visibilidade por perfil Cooperado permanece pendente, sem regra de acesso inventada.
