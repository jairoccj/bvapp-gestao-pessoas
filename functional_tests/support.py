"""Autor: Jairo Costa da Cunha Junior | Módulo: suporte Selenium CT001–CT012 | Requisitos: RF02004–RF02009, RF1.8, RF02017"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


class BrowserPage:
    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, 10)

    def open(self, path):
        self.driver.get(self.base_url + path)

    def visible(self, testid):
        return self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, f'[data-testid="{testid}"]')))

    def fill(self, testid, value):
        element = self.visible(testid)
        element.clear()
        element.send_keys(value)

    def click(self, testid):
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, f'[data-testid="{testid}"]'))).click()
        if testid == "salvar":
            self.wait.until(lambda driver: driver.find_elements(By.CSS_SELECTOR, '[data-testid="aviso-erro"], [data-testid="aviso-sucesso"]'))
        elif testid == "consultar":
            self.wait.until(lambda driver: "?" in driver.current_url)
        else:
            self.wait.until(lambda driver: driver.execute_script("return document.readyState") == "complete")

    def select(self, testid, value):
        Select(self.visible(testid)).select_by_value(value)

    def text(self, testid):
        return self.visible(testid).text

    def first_detail_link(self):
        return self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'tbody a[data-testid^="detalhe-"]')))

    def first_record(self):
        return self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'tbody tr[data-testid^="registro-"]')))

    def detail_for(self, text):
        row = self.wait.until(lambda driver: next(
            (item for item in driver.find_elements(By.CSS_SELECTOR, 'tbody tr[data-testid^="registro-"]') if text in item.text),
            False,
        ))
        row.find_element(By.CSS_SELECTOR, 'a[data-testid^="detalhe-"]').click()

    def activate_user(self, username):
        self.open("/")
        self.select("usuario-ativo", username)
        submit = self.visible("usar-usuario")
        submit.click()
        self.wait.until(EC.staleness_of(submit))
        self.visible("usuario-ativo")


def fill_form(page, values):
    for name, value in values.items():
        selector = f"campo-{name}"
        if name == "cooperado_id":
            page.select(selector, value)
        else:
            page.fill(selector, value)
    page.click("salvar")


def enter_detail(page):
    return page.first_detail_link().click()
