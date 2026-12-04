"""Autor: Jairo Costa da Cunha Junior | Módulo: infraestrutura Selenium CT001–CT012 | Requisitos: RF02004–RF02009, RF1.8, RF02017"""
from datetime import datetime, timezone
import os
from threading import Thread
from werkzeug.serving import make_server
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Executa Chromium sem interface gráfica")
    parser.addoption("--driver-path", default=None, help="Caminho para ChromeDriver local")


@pytest.fixture
def clock():
    return lambda: datetime(2026, 1, 2, 3, 4, tzinfo=timezone.utc)


@pytest.fixture
def data_dir(tmp_path):
    return tmp_path


@pytest.fixture
def app(data_dir, clock):
    from app import create_app
    return create_app(data_dir=data_dir, clock=clock)


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def live_server(data_dir, clock):
    from app import create_app
    application = create_app(data_dir=data_dir, clock=clock)
    server = make_server("127.0.0.1", 0, application, threaded=True)
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


@pytest.fixture
def base_url(live_server):
    return live_server


@pytest.fixture
def browser(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1400,1000")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    if os.environ.get("BVAPP_CHROME_BINARY"):
        options.binary_location = os.environ["BVAPP_CHROME_BINARY"]
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")
    driver_path = request.config.getoption("--driver-path") or os.environ.get("CHROMEDRIVER")
    service = ChromeService(executable_path=driver_path) if driver_path else None
    driver = webdriver.Chrome(options=options, service=service) if service else webdriver.Chrome(options=options)
    driver.implicitly_wait(0)
    try:
        yield driver
    finally:
        driver.quit()
