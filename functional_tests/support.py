"""Autor: Jairo Costa da Cunha Junior | Módulo: suporte Selenium CT001–CT012 | Requisitos: RF02004–RF02009, RF1.8, RF02017"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def wait_visible(driver, selector, timeout=10):
    """Aguarda um seletor CSS ficar visível no DOM."""
    return WebDriverWait(driver, timeout).until(EC.visibility_of_element_located((By.CSS_SELECTOR, selector)))


def clear_and_type(driver, selector, value, timeout=10):
    """Limpa um campo já visível e digita seu valor."""
    field = wait_visible(driver, selector, timeout)
    field.clear()
    if value:
        field.send_keys(value)
    return field
